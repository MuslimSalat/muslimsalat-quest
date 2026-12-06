package com.muslimsalat.quest.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.muslimsalat.quest.BuildConfig
import com.muslimsalat.quest.alarm.AdhanService
import com.muslimsalat.quest.app
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.core.AsrChoice
import com.muslimsalat.quest.core.EventKind
import com.muslimsalat.quest.core.Face
import com.muslimsalat.quest.core.Prayer
import com.muslimsalat.quest.core.REMINDER_CHOICES
import com.muslimsalat.quest.core.SUHOOR_CHOICES
import com.muslimsalat.quest.core.ThemeChoice
import com.muslimsalat.quest.core.TimeFormat
import com.muslimsalat.quest.data.AppState
import com.muslimsalat.quest.data.Method
import com.muslimsalat.quest.store.Tip
import com.muslimsalat.quest.store.TipResult
import com.muslimsalat.quest.store.Tips
import kotlinx.coroutines.launch
import java.time.Instant
import java.time.LocalDate

private fun modeName(m: AlertMode) = when (m) { AlertMode.ADHAN -> "Adhan"; AlertMode.CHIME -> "Chime"; AlertMode.SILENT -> "Silent notice"; AlertMode.OFF -> "Off" }

@Composable
fun SettingsRoot(state: AppState, back: () -> Unit, go: (Screen) -> Unit) {
    val s = state.settings
    val place = state.data?.meta?.city ?: s.chosenPlace?.city.orEmpty()
    Page("Settings", back) {
        Card {
            Item("Location", place, onClick = { go(Screen.LOCATION) })
            Item("Calculation method", s.methodName ?: "My local mosque", onClick = { go(Screen.METHOD) })
            Item("Asr", if (s.asr == AsrChoice.AUTO) "As the mosque" else s.asr.name.lowercase().replaceFirstChar { it.uppercase() }, onClick = { go(Screen.ASR) })
            Item("Alerts", modeName(s.mode(Prayer.FAJR)), onClick = { go(Screen.ALERTS) })
        }
        Card {
            Item("Ramadan", "Automatic", onClick = { go(Screen.RAMADAN) })
            Item("Display", (if (s.face == Face.ASTROLABE) "Astrolabe" else "Simple") + " · " + s.theme.name.lowercase().replaceFirstChar { it.uppercase() }, onClick = { go(Screen.DISPLAY) })
            Item("General", "English", onClick = { go(Screen.GENERAL) })
        }
        Card { Item("About", BuildConfig.VERSION_NAME, onClick = { go(Screen.ABOUT) }) }
    }
}

@Composable
fun MethodScreen(state: AppState, back: () -> Unit) {
    val app = LocalContext.current.app
    var methods by remember { mutableStateOf(emptyList<Method>()) }
    LaunchedEffect(Unit) { methods = app.repo.methods() }
    val s = state.settings
    Page("Calculation method", back) {
        Card {
            Item("Automatic: my local mosque", sub = state.data?.meta?.methodName?.let { "$it · recommended" } ?: "recommended", selected = s.method == null,
                onClick = { app.repo.update { it.copy(method = null, methodName = null) } })
        }
        Group("Or choose one")
        Card {
            methods.forEach { m ->
                Item(m.name, sub = m.summary, selected = s.method == m.id, onClick = { app.repo.update { it.copy(method = m.id, methodName = m.name) } })
            }
        }
        Note("Choosing one replaces your local mosque's timetable. Automatic is always one tap away.")
    }
}

@Composable
fun AsrScreen(state: AppState, back: () -> Unit) {
    val app = LocalContext.current.app
    Page("Asr", back) {
        Card {
            Item("Automatic: as my local mosque", selected = state.settings.asr == AsrChoice.AUTO, onClick = { app.repo.update { it.copy(asr = AsrChoice.AUTO) } })
            Item("Standard", sub = "Shafi'i, Maliki, Hanbali", selected = state.settings.asr == AsrChoice.STANDARD, onClick = { app.repo.update { it.copy(asr = AsrChoice.STANDARD) } })
            Item("Hanafi", sub = "Later Asr", selected = state.settings.asr == AsrChoice.HANAFI, onClick = { app.repo.update { it.copy(asr = AsrChoice.HANAFI) } })
        }
    }
}

@Composable
fun AlertsScreen(state: AppState, back: () -> Unit) {
    val context = LocalContext.current
    val app = context.app
    val s = state.settings
    var one by remember { mutableStateOf<Prayer?>(null) }
    val prayer = one
    if (prayer != null) {
        Page(Words.prayer(context, prayer) + " alert", { one = null }) {
            Card {
                AlertMode.entries.filter { prayer != Prayer.SUNRISE || it == AlertMode.SILENT || it == AlertMode.OFF }.forEach { m ->
                    Item(modeName(m), sub = when (m) { AlertMode.ADHAN -> "The call to prayer, with Stop"; AlertMode.CHIME -> "A short ring"; AlertMode.SILENT -> "A pop-up, no sound"; AlertMode.OFF -> "" },
                        selected = s.mode(prayer) == m, onClick = { app.repo.update { it.withMode(prayer, m) } })
                }
            }
            if (prayer != Prayer.SUNRISE) OutlineButton("Play the adhan") { preview(context, prayer) }
            Note("Follows your Quest's volume and Do Not Disturb.")
        }
        return
    }
    Page("Alerts", back) {
        Card {
            Item("Set all", modeName(s.mode(Prayer.FAJR)), onClick = { app.repo.update { it.withAllModes(if (s.mode(Prayer.FAJR) == AlertMode.ADHAN) AlertMode.CHIME else AlertMode.ADHAN) } })
        }
        Card { Prayer.entries.forEach { p -> Item(Words.prayer(context, p), modeName(s.mode(p)), onClick = { one = p }) } }
        Card {
            Item("Reminder before prayer", if (s.reminderMinutes == 0) "Off" else "${s.reminderMinutes} min", onClick = {
                val next = REMINDER_CHOICES[(REMINDER_CHOICES.indexOf(s.reminderMinutes) + 1) % REMINDER_CHOICES.size]
                app.repo.update { it.copy(reminderMinutes = next) }
            })
            Text("Adhan volume", Modifier.padding(start = 16.dp, top = 8.dp), color = palette.ink)
            VolumeSlider(s.adhanVolume) { v -> app.repo.update { it.copy(adhanVolume = v) } }
        }
    }
}

private fun preview(context: android.content.Context, prayer: Prayer) {
    val now = Instant.now()
    val event = AlarmEvent(now, EventKind.PRAYER, prayer, LocalDate.now(), AlertMode.ADHAN)
    androidx.core.content.ContextCompat.startForegroundService(context, AdhanService.play(context, event, preview = true))
}

@Composable
fun RamadanScreen(state: AppState, back: () -> Unit) {
    val app = LocalContext.current.app
    val s = state.settings
    Page("Ramadan", back) {
        Note("Turns on and off by itself from the Hijri date.")
        Group("Suhoor reminder, before Imsak")
        Segmented(SUHOOR_CHOICES.map { if (it == 0) "Off" else "$it" }, SUHOOR_CHOICES.indexOf(s.suhoorMinutes).coerceAtLeast(0)) { i -> app.repo.update { it.copy(suhoorMinutes = SUHOOR_CHOICES[i]) } }
        Card { SwitchItem("Imsak alert", s.imsakAlert, "Chime. Never an adhan.") { v -> app.repo.update { it.copy(imsakAlert = v) } } }
        Group("Hijri date adjustment")
        Segmented(listOf("−2", "−1", "0", "+1", "+2"), s.hijriAdjust + 2) { i -> app.repo.update { it.copy(hijriAdjust = i - 2) } }
        Note("Change it if your mosque's moon sighting differs.")
    }
}

@Composable
fun DisplayScreen(state: AppState, back: () -> Unit) {
    val app = LocalContext.current.app
    val s = state.settings
    Page("Display", back) {
        Group("Clock face")
        Segmented(listOf("Astrolabe", "Simple"), s.face.ordinal) { i -> app.repo.update { it.copy(face = Face.entries[i]) } }
        Segmented(listOf("System", "12 hour", "24 hour"), s.timeFormat.ordinal) { i -> app.repo.update { it.copy(timeFormat = TimeFormat.entries[i]) } }
        Segmented(listOf("System", "Light", "Dark"), s.theme.ordinal) { i -> app.repo.update { it.copy(theme = ThemeChoice.entries[i]) } }
        Card {
            SwitchItem("Show seconds", s.showSeconds) { v -> app.repo.update { it.copy(showSeconds = v) } }
            SwitchItem("Show sunrise", s.showSunrise) { v -> app.repo.update { it.copy(showSunrise = v) } }
            SwitchItem("Hide buttons when idle", s.hideButtons) { v -> app.repo.update { it.copy(hideButtons = v) } }
        }
    }
}

@Composable
fun GeneralScreen(back: () -> Unit, go: (Screen) -> Unit) {
    Page("General", back) {
        Card {
            Item("Language", "System")
            Item("How alerts work on Quest", onClick = { go(Screen.HONEST) })
            Item("Placing the clock", onClick = { go(Screen.PLACING) })
        }
    }
}

@Composable
fun AboutScreen(back: () -> Unit, go: (Screen) -> Unit) {
    Page("About", back) {
        Column { Text("MuslimSalat for Quest", style = Title, color = palette.ink); Text("Version ${BuildConfig.VERSION_NAME}", color = palette.muted) }
        // SPEC section 8: tips live here only, and only when the store offers them.
        if (Tips.enabled) Card { Item("Support MuslimSalat", onClick = { go(Screen.SUPPORT) }) }
        Text("No account, ads or tracking. Times from muslimsalat.com.", color = palette.muted)
    }
}

@Composable
fun SupportScreen(back: () -> Unit) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var tips by remember { mutableStateOf<List<Tip>?>(null) }
    var result by remember { mutableStateOf<TipResult?>(null) }
    var busy by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) { tips = Tips.load(context, context.app.scope) }
    if (result == TipResult.Thanks) {
        Page("Thank you", back, foot = { GoldButton("Done", onClick = back) }) {
            Text("Your support helps keep MuslimSalat free. JazakAllahu khayran.", color = palette.ink)
        }
        return
    }
    Page("Support MuslimSalat", back) {
        Text("MuslimSalat is free, with no ads, and we hope to keep it that way.", color = palette.ink)
        Text("If it helps you pray on time, you can optionally support its upkeep and improvement.", color = palette.ink)
        tips?.chunked(2)?.forEach { pair ->
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                pair.forEach { tip ->
                    Box(Modifier.weight(1f)) {
                        GoldButton(tip.price ?: tip.planned, enabled = tip.price != null && !busy) {
                            busy = true
                            scope.launch { result = Tips.give(tip.sku); busy = false }
                        }
                    }
                }
            }
        }
        if (result == TipResult.Failed) Note("The purchase did not go through. You can try again.", warn = true)
        Text("Your support is entirely optional. Every feature stays free whether or not you contribute.", color = palette.muted)
    }
}

@Composable
fun PlacingScreen(back: () -> Unit) {
    Page("Placing the clock", back) {
        Card {
            Item("1. Grab the bar under the clock", sub = "Pinch or hold the trigger on the handle and carry the window.", chevron = false)
            Item("2. Push it against a wall", sub = "It snaps flat to the wall. For a desk, leave it floating just above.", chevron = false)
            Item("3. Drag a corner to resize", sub = "Small shows a compact clock. Wide shows the large one for across the room.", chevron = false)
        }
        Note("Horizon OS decides where windows open. After a restart the window may open somewhere else.")
    }
}

@Composable
fun HonestScreen(back: () -> Unit) {
    Page("Keeping it there", back) {
        Note("Horizon OS decides where windows open. The app cannot move itself or know which wall it is on.")
        Note("After a restart or a system update the window may open somewhere else. Open MuslimSalat and push it back to the wall.")
        Note("Closing the window stops the clock on screen, not your alerts.")
        Note("Alerts sound only while your Quest is awake. Keep your phone or watch for the rest of the day.")
    }
}
