package com.muslimsalat.quest.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.muslimsalat.quest.alarm.Playing
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.core.Face
import com.muslimsalat.quest.core.Prayer
import com.muslimsalat.quest.core.RowState
import com.muslimsalat.quest.core.RowType
import com.muslimsalat.quest.core.TimesData
import com.muslimsalat.quest.core.Today
import com.muslimsalat.quest.core.TodayRow
import com.muslimsalat.quest.core.TodayView
import com.muslimsalat.quest.data.AppState
import java.time.Duration
import java.time.Instant
import java.time.format.DateTimeFormatter
import java.util.Locale

private val ARABIC = mapOf(
    "fajr" to "الفجر", "rise" to "الشروق", "dhuhr" to "الظهر", "jumuah" to "الجمعة", "asr" to "العصر",
    "maghrib" to "المغرب", "isha" to "العشاء", "suhoor" to "السحور", "imsak" to "الإمساك",
)

private fun key(row: TodayRow) = when {
    row.type == RowType.SUHOOR -> "suhoor"
    row.type == RowType.IMSAK -> "imsak"
    row.prayer == Prayer.SUNRISE -> "rise"
    row.jumuah -> "jumuah"
    else -> row.prayer.key
}

private fun minutesOf(data: TimesData, at: Instant): Float {
    val t = at.atZone(data.meta.zone)
    return t.hour * 60f + t.minute
}

/** What the face shows at one moment, worked out once for both faces and both sizes. */
class ClockFace(val view: TodayView, val data: TimesData, val state: AppState, val now: Instant, val context: android.content.Context) {
    val settings = state.settings
    val zone = data.meta.zone
    val left = Duration.between(now, view.next.at).coerceAtLeast(Duration.ZERO)
    private val total = left.seconds
    val big = String.format(Locale.ROOT, "%d:%02d", total / 3600, total % 3600 / 60)
    val small = if (settings.showSeconds) String.format(Locale.ROOT, ":%02d", total % 60) else ""
    val label: String
        get() = when {
            view.next.iftar -> "Fasting ends in"
            else -> "${Words.prayer(context, view.next.prayer, view.next.jumuah)} in"
        }
    val sub: String get() = "${Words.prayer(context, view.next.prayer, view.next.jumuah, view.next.iftar)} at ${Words.time(context, settings, view.next.at, zone)}"
    val nowMinutes: Float get() = minutesOf(data, now) + now.atZone(zone).second / 60f
    val marks: List<Mark>
        get() = view.rows.map { r ->
            Mark(
                key(r), minutesOf(data, r.at),
                when (r.state) { RowState.NOW -> Mark.State.NOW; RowState.NEXT -> Mark.State.NEXT; RowState.PAST -> Mark.State.PAST; RowState.UPCOMING -> Mark.State.LATER },
                ARABIC[key(r)].orEmpty(),
            )
        }
    val sunrise: Float get() = data.days[view.date]?.sunrise?.let { it.hour * 60f + it.minute } ?: 420f
    val sunset: Float get() = data.days[view.date]?.maghrib?.let { it.hour * 60f + it.minute } ?: 1080f
    fun name(r: TodayRow): String = when (r.type) {
        RowType.SUHOOR -> "Suhoor reminder"
        RowType.IMSAK -> "Imsak"
        else -> if (r.endsSuhoor) "${Words.prayer(context, r.prayer)} · suhoor ends" else Words.prayer(context, r.prayer, r.jumuah, r.iftar)
    }
    fun time(r: TodayRow) = Words.time(context, settings, r.at, zone)
    val times get() = "Times: ${data.meta.methodName}"
    val date: String get() = DateTimeFormatter.ofPattern("EEEE d MMMM").format(view.date)
}

@Composable
fun ClockBody(face: ClockFace, banner: @Composable () -> Unit, onQibla: () -> Unit, onSettings: () -> Unit, playing: Playing?) {
    BoxWithConstraints(Modifier.fillMaxSize()) {
        val wide = maxWidth >= 700.dp
        val p = palette
        val bgColor = p.bg
        Column(Modifier.fillMaxSize().background(bgColor)) {
            if (wide) Large(face, banner, onQibla, onSettings, this@BoxWithConstraints.maxHeight) else Compact(face, banner, onQibla, onSettings, this@BoxWithConstraints.maxWidth, this@BoxWithConstraints.maxHeight)
        }
    }
}

@Composable
private fun Header(face: ClockFace, onQibla: () -> Unit, onSettings: () -> Unit, wide: Boolean) {
    val p = palette
    Row(Modifier.fillMaxWidth().heightIn(min = 52.dp).padding(horizontal = 12.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(if (wide) face.date else face.data.meta.city, color = p.ink, fontWeight = FontWeight.SemiBold, fontSize = if (wide) 20.sp else 16.sp, fontFamily = if (wide) Fraunces else null)
            val sub = face.view.hijri?.let { "${it.day} ${hijriMonth(it.month)} ${it.year}" + if (wide) " · ${face.data.meta.city}" else "" }
            if (face.view.ramadanDay != null && !wide) Text("Ramadan ${face.view.ramadanDay}", color = p.goldText, fontSize = 12.sp)
            else if (wide && sub != null) Text(sub, color = p.muted, fontSize = 13.sp)
        }
        TextButtonBox("Qibla", onQibla)
        TextButtonBox("Settings", onSettings)
    }
}

private val HIJRI = listOf("Muharram", "Safar", "Rabi I", "Rabi II", "Jumada I", "Jumada II", "Rajab", "Sha'ban", "Ramadan", "Shawwal", "Dhu al-Qadah", "Dhu al-Hijjah")
fun hijriMonth(m: Int) = HIJRI.getOrElse(m - 1) { "" }

@Composable
private fun TextButtonBox(text: String, onClick: () -> Unit) {
    val p = palette
    Text(text, Modifier.clip(RoundedCornerShape(22.dp)).clickable(onClick = onClick).heightIn(min = 44.dp).padding(horizontal = 12.dp, vertical = 12.dp), color = p.goldText, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
}

@Composable
private fun ColumnScope.Compact(face: ClockFace, banner: @Composable () -> Unit, onQibla: () -> Unit, onSettings: () -> Unit, w: Dp, h: Dp) {
    val p = palette
    Header(face, onQibla, onSettings, false)
    Column(Modifier.weight(1f).fillMaxWidth().verticalScroll(rememberScrollState()).padding(horizontal = 10.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        banner()
        if (face.settings.face == Face.ASTROLABE) {
            val size = minOf(w - 20.dp, h * .52f).coerceAtLeast(180.dp)
            Astrolabe(face.marks, face.nowMinutes, face.sunrise, face.sunset, size = size) { CountdownCore(face.label, face.big, face.small, face.sub, size) }
        } else {
            Spacer(Modifier.height(8.dp))
            SimpleCountdown(face, 64.sp)
        }
        Spacer(Modifier.height(6.dp))
        val rows = face.view.rows
        val half = (rows.size + 1) / 2
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(7.dp)) {
            Column(Modifier.weight(1f)) { rows.take(half).forEach { Cell(face, it) } }
            Column(Modifier.weight(1f)) { rows.drop(half).forEach { Cell(face, it) } }
        }
        Text(face.times, color = p.muted, fontSize = 11.sp, textAlign = TextAlign.Center, modifier = Modifier.padding(vertical = 6.dp))
    }
}

@Composable
private fun SimpleCountdown(face: ClockFace, size: androidx.compose.ui.unit.TextUnit) {
    val p = palette
    Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Text(face.label, color = p.muted, fontWeight = FontWeight.SemiBold)
        Text(face.big + face.small, color = p.goldText, fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = size)
        Text(face.sub, color = p.ink)
    }
}

@Composable
private fun Cell(face: ClockFace, r: TodayRow) {
    val p = palette
    val next = r.state == RowState.NEXT
    val now = r.state == RowState.NOW
    val past = r.state == RowState.PAST
    Row(
        Modifier.fillMaxWidth().heightIn(min = 28.dp).padding(vertical = 1.dp).clip(RoundedCornerShape(14.dp))
            .background(if (now) p.gold.copy(alpha = .18f) else Color.Transparent)
            .then(if (next) Modifier.border(2.dp, p.gold, RoundedCornerShape(14.dp)) else Modifier)
            .padding(horizontal = 10.dp, vertical = 4.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(face.name(r).replace("Suhoor reminder", "Suhoor rem.").replace("Iftar — Maghrib", "Iftar"), Modifier.weight(1f), color = if (past) p.muted else p.ink, fontSize = 13.5.sp, maxLines = 1)
        Text(face.time(r), color = if (past) p.muted else p.ink, fontWeight = if (past) FontWeight.Normal else FontWeight.SemiBold, fontSize = 13.5.sp)
    }
}

@Composable
private fun Large(face: ClockFace, banner: @Composable () -> Unit, onQibla: () -> Unit, onSettings: () -> Unit, h: Dp) {
    val p = palette
    Row(Modifier.fillMaxSize()) {
        Column(Modifier.width(586.dp.coerceAtMost(h * .95f + 56.dp)).fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
            if (face.settings.face == Face.ASTROLABE) {
                val size = (h - 70.dp).coerceIn(240.dp, 530.dp)
                Astrolabe(face.marks, face.nowMinutes, face.sunrise, face.sunset, size = size) { CountdownCore(face.label, face.big, face.small, face.sub, size) }
            } else SimpleCountdown(face, 120.sp)
        }
        Column(Modifier.weight(1f).fillMaxSize().background(p.card).padding(horizontal = 16.dp, vertical = 8.dp)) {
            Header(face, onQibla, onSettings, true)
            banner()
            Column(Modifier.weight(1f), verticalArrangement = Arrangement.Center) {
                val dense = face.view.rows.size > 6
                face.view.rows.forEach { r -> BigRow(face, r, dense) }
            }
            Text(face.times, color = p.muted, fontSize = 12.sp)
            Text("Alerts sound while your Quest is awake", color = p.muted, fontSize = 12.sp)
        }
    }
}

@Composable
private fun BigRow(face: ClockFace, r: TodayRow, dense: Boolean) {
    val p = palette
    val past = r.state == RowState.PAST
    val ink = when (r.state) { RowState.NOW -> p.goldText; RowState.PAST -> p.muted; else -> p.ink }
    Row(
        Modifier.fillMaxWidth().heightIn(min = if (dense) 50.dp else 58.dp).padding(vertical = 2.dp).clip(RoundedCornerShape(30.dp))
            .background(if (r.state == RowState.NOW) p.gold.copy(alpha = .16f) else Color.Transparent)
            .then(if (r.state == RowState.NEXT) Modifier.border(2.dp, p.gold, RoundedCornerShape(30.dp)) else Modifier)
            .padding(horizontal = 14.dp),
        verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(10.dp),
    ) {
        Text(face.name(r), color = ink, fontSize = if (dense) 17.sp else 21.sp, fontWeight = FontWeight.Medium)
        Text(ARABIC[key(r)].orEmpty(), color = if (past) p.muted else p.muted, fontFamily = Amiri, fontSize = 18.sp, modifier = Modifier.weight(1f))
        Text(alertMark(r.mode), color = p.muted, fontSize = 14.sp)
        Text(face.time(r), color = ink, fontWeight = if (past) FontWeight.Normal else FontWeight.SemiBold, fontSize = if (dense) 19.sp else 23.sp)
    }
}

private fun alertMark(mode: AlertMode) = when (mode) { AlertMode.ADHAN -> "♪"; AlertMode.CHIME -> "♫"; AlertMode.SILENT -> "·"; AlertMode.OFF -> "×" }

fun todayView(state: AppState, now: Instant): TodayView? = state.data?.let { Today.view(it, state.settings, now) }
