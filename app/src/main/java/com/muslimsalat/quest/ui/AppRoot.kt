package com.muslimsalat.quest.ui

import android.Manifest
import android.content.pm.PackageManager
import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.ContextCompat
import com.muslimsalat.quest.BuildConfig
import com.muslimsalat.quest.alarm.AdhanService
import com.muslimsalat.quest.alarm.AdhanState
import com.muslimsalat.quest.alarm.Alerts
import com.muslimsalat.quest.alarm.Device
import com.muslimsalat.quest.alarm.Notifier
import com.muslimsalat.quest.app
import com.muslimsalat.quest.core.Banner
import com.muslimsalat.quest.core.Banners
import com.muslimsalat.quest.core.Late
import java.time.Instant
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch

enum class Screen { SETTINGS, LOCATION, METHOD, ASR, ALERTS, RAMADAN, DISPLAY, GENERAL, ABOUT, SUPPORT, QIBLA, PLACING, HONEST }

@Composable
fun AppRoot() {
    val context = LocalContext.current
    val app = context.app
    val state by app.repo.state.collectAsState()
    MuslimSalatTheme(state.settings.theme) {
        val stack = remember { mutableStateListOf<Screen>() }
        BackHandler(stack.isNotEmpty()) { stack.removeAt(stack.lastIndex) }
        val push: (Screen) -> Unit = { stack.add(it) }
        val back: () -> Unit = { if (stack.isNotEmpty()) stack.removeAt(stack.lastIndex) }
        val playing by AdhanState.now.collectAsState()
        Box(Modifier.fillMaxSize().background(palette.bg)) {
            when {
                !state.settings.setupDone -> FirstRun(state)
                stack.isNotEmpty() -> when (stack.last()) {
                    Screen.SETTINGS -> SettingsRoot(state, back, push)
                    Screen.LOCATION -> LocationScreen(state, back)
                    Screen.METHOD -> MethodScreen(state, back)
                    Screen.ASR -> AsrScreen(state, back)
                    Screen.ALERTS -> AlertsScreen(state, back)
                    Screen.RAMADAN -> RamadanScreen(state, back)
                    Screen.DISPLAY -> DisplayScreen(state, back)
                    Screen.GENERAL -> GeneralScreen(back, push)
                    Screen.ABOUT -> AboutScreen(back, push)
                    Screen.SUPPORT -> SupportScreen(back)
                    Screen.QIBLA -> QiblaScreen(state, back)
                    Screen.PLACING -> PlacingScreen(back)
                    Screen.HONEST -> HonestScreen(back)
                }
                else -> ClockHome(state, push)
            }
            playing?.let { AdhanOverlay(it, state) }
        }
    }
}

@Composable
private fun ClockHome(state: com.muslimsalat.quest.data.AppState, push: (Screen) -> Unit) {
    val context = LocalContext.current
    val app = context.app
    val now by produceState(Instant.now()) {
        while (true) { value = Instant.now(); delay(1000) }
    }
    var missedSince by remember { mutableStateOf(app.repo.heardSince) }
    val notifOff = !Notifier(context).allowed()
    val permission = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }
    val face = remember(state, now.epochSecond) { todayView(state, now)?.let { ClockFace(it, state.data!!, state, now, context) } }
    if (face == null) {
        Expired(state.offline)
        return
    }
    val missed = remember(state, now.epochSecond / 30, missedSince) {
        Late.missed(state.data!!, state.settings, Instant.ofEpochMilli(missedSince), Alerts(context).heard(), now)
    }
    val banner = Banners.pick(
        BuildConfig.VERSION_NAME, state.apps, state.memory, !Device.exactAlarms(context), missed, notifOff, state.offline,
    )
    ClockBody(
        face,
        banner = {
            banner?.let {
                BannerView(it, onDismiss = {
                    when (it) {
                        is Banner.Missed -> { app.repo.heardSince = now.toEpochMilli(); missedSince = now.toEpochMilli() }
                        is Banner.UpdateAvailable -> app.repo.dismissUpdate(it.version)
                        is Banner.NoticeBanner -> app.repo.seeNotice(it.notice.id)
                        Banner.NotificationsOff -> app.repo.dismissNotificationsBanner()
                        else -> Unit
                    }
                }, onAction = {
                    when (it) {
                        Banner.NotificationsOff -> permission.launch(Manifest.permission.POST_NOTIFICATIONS)
                        Banner.AlarmPermission -> context.startActivity(android.content.Intent(android.provider.Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM).setData(android.net.Uri.parse("package:${context.packageName}")))
                        else -> Unit
                    }
                }, state)
            }
        },
        onQibla = { push(Screen.QIBLA) }, onSettings = { push(Screen.SETTINGS) }, playing = null,
    )
}

@Composable
private fun Expired(offline: Boolean) {
    val app = LocalContext.current.app
    val p = palette
    Column(Modifier.fillMaxSize().padding(32.dp), verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
        Text("No saved times for today", style = Title, color = p.ink, textAlign = TextAlign.Center)
        Text(
            if (offline) "The last saved month has ended. Connect to the internet and alerts start again." else "Getting today's times…",
            color = p.muted, textAlign = TextAlign.Center, modifier = Modifier.padding(vertical = 12.dp),
        )
        LaunchedEffect(Unit) { app.repo.refresh(force = true); app.changed() }
        GoldButton("Try again") { app.scope.launch { app.repo.refresh(force = true); app.changed() } }
    }
}

@Composable
private fun BannerView(banner: Banner, onDismiss: () -> Unit, onAction: (Banner) -> Unit, state: com.muslimsalat.quest.data.AppState) {
    val p = palette
    val context = LocalContext.current
    val (title, sub, action) = when (banner) {
        is Banner.UpdateRequired -> Triple("Please update", banner.message.ifBlank { "This version has an alert timing bug." }, "Update")
        Banner.AlarmPermission -> Triple("Alerts may be late", "Exact alarms are not allowed.", "Fix")
        is Banner.Missed -> Triple(
            "While your Quest was asleep",
            banner.events.joinToString(" and ") { "${Words.name(context, it)} ${Words.time(context, state.settings, it.at, state.data!!.meta.zone)}" } + " passed. No adhan is played late.",
            "",
        )
        is Banner.NoticeBanner -> Triple("Notice", banner.notice.text, "")
        is Banner.UpdateAvailable -> Triple("Update available", "Version ${banner.version}", "")
        Banner.NotificationsOff -> Triple("Notifications are off", "The adhan still plays. Pop-ups are hidden.", "Allow")
        Banner.Offline -> Triple("Offline", "Using saved times. Alerts keep working.", "")
    }
    Row(
        Modifier.fillMaxWidth().padding(vertical = 6.dp).clip(RoundedCornerShape(16.dp)).background(p.card).padding(12.dp),
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        Column(Modifier.weight(1f)) {
            Text(title, color = p.ink, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
            Text(sub, color = p.muted, fontSize = 12.sp)
        }
        if (action.isNotEmpty()) Text(action, Modifier.clip(RoundedCornerShape(20.dp)).clickable { onAction(banner) }.padding(10.dp), color = p.goldText, fontWeight = FontWeight.SemiBold)
        if (banner !is Banner.UpdateRequired && banner !is Banner.AlarmPermission && banner !is Banner.Offline) {
            Text("×", Modifier.clickable(onClick = onDismiss).padding(8.dp), color = p.muted, fontSize = 20.sp)
        }
    }
}

@Composable
private fun AdhanOverlay(playing: com.muslimsalat.quest.alarm.Playing, state: com.muslimsalat.quest.data.AppState) {
    val context = LocalContext.current
    val p = palette
    val progress by produceState(0f) { while (true) { value = playing.elapsed().toFloat() / playing.durationMs; delay(250) } }
    Column(
        Modifier.fillMaxSize().background(p.bg).clickable { AdhanService.stopNow(context) }.padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.SpaceEvenly,
    ) {
        Text("It is time for", color = p.muted)
        Text(Words.name(context, playing.event), style = Title.copy(fontSize = 44.sp), color = p.ink)
        Text(state.data?.meta?.city.orEmpty() + " · " + Words.time(context, state.settings, playing.event.at, state.data?.meta?.zone ?: java.time.ZoneId.systemDefault()), color = p.muted)
        Astrolabe(emptyList(), 0f, 420f, 1080f, size = 300.dp, sounding = progress) {
            Text(arabicCall(playing.event.prayer), color = androidx.compose.ui.graphics.Color(0xFFFFE19A), fontFamily = Amiri, fontSize = 30.sp, textAlign = TextAlign.Center)
        }
        Column(horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(6.dp)) {
            GoldButton("Stop adhan") { AdhanService.stopNow(context) }
            Text("or tap anywhere", color = p.muted, fontSize = 12.sp)
        }
    }
}

private fun arabicCall(prayer: com.muslimsalat.quest.core.Prayer) =
    if (prayer == com.muslimsalat.quest.core.Prayer.FAJR) "حَيَّ عَلَى الْفَلَاحِ" else "حَيَّ عَلَى الصَّلَاةِ"
