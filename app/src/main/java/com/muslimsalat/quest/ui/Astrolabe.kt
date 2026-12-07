package com.muslimsalat.quest.ui

import android.graphics.Paint
import android.graphics.Path
import android.graphics.Typeface
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.layout.ContentScale
import androidx.core.content.res.ResourcesCompat
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.material3.Text
import com.muslimsalat.quest.R
import kotlin.math.cos
import kotlin.math.sin

/** One bead on the dial: where a time falls, in minutes after midnight, and how it stands now. */
data class Mark(val key: String, val minutes: Float, val state: Mark.State, val arabic: String) {
    enum class State { PAST, NOW, NEXT, LATER }
}

private val ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
fun arabicNumber(n: Int) = n.toString().map { ARABIC_DIGITS[it - '0'] }.joinToString("")

/** Noon at the top, midnight at the bottom. */
fun dialAngle(minutes: Float) = (minutes / 60f - 12f) * 15f

private fun polar(r: Float, deg: Float): Offset {
    val t = Math.toRadians(deg.toDouble())
    return Offset((r * sin(t)).toFloat(), (-r * cos(t)).toFloat())
}

private val BRASS = listOf(Color(0xFFFFF0BC), Color(0xFFE7BF63), Color(0xFFC4953A), Color(0xFFF0CF7C), Color(0xFF7E5A18))

/**
 * The astrolabe: the logo's throne, the brass limb with the 24 hours, the band of prayer periods with a bead
 * at each time, the pierced rete, and a rule carrying the sun (a crescent at night). No star shapes.
 */
@Composable
fun Astrolabe(
    marks: List<Mark>,
    nowMinutes: Float,
    sunrise: Float,
    sunset: Float,
    modifier: Modifier = Modifier,
    size: androidx.compose.ui.unit.Dp,
    sounding: Float? = null,
    center: @Composable () -> Unit,
) {
    val amiri = ResourcesCompat.getFont(LocalContext.current, R.font.amiri_bold)
    val night = nowMinutes < sunrise || nowMinutes >= sunset
    Box(modifier.size(size), contentAlignment = Alignment.Center) {
        // the throne sits behind, larger than the dial
        Image(painterResource(R.drawable.throne), null, Modifier.size(size * 1.19f), contentScale = ContentScale.Fit)
        Canvas(Modifier.size(size)) {
            val k = this.size.minDimension / 600f
            drawContext.canvas.save()
            drawContext.canvas.translate(this.size.width / 2, this.size.height / 2)
            drawContext.canvas.scale(k, k)
            limb(amiri)
            plate(sunrise, sunset)
            if (sounding == null) band(marks, amiri) else soundingBand(sounding)
            drawContext.canvas.restore()
        }
        Image(
            painterResource(R.drawable.rete), null,
            Modifier.size(size * 0.97f * (460f / 600f) / 0.515f / 1.0f).alpha(0.74f).rotate(if (sounding == null) dialAngle(nowMinutes) else 0f),
            contentScale = ContentScale.Fit,
        )
        Box(Modifier.size(size * 0.62f).alpha(0.95f).then(Modifier), contentAlignment = Alignment.Center) {
            Canvas(Modifier.fillMaxSize()) {
                drawCircle(Brush.radialGradient(listOf(Color(0xF70B112E), Color(0xD10B112E), Color.Transparent), this.center, this.size.minDimension / 2), this.size.minDimension / 2)
            }
        }
        Canvas(Modifier.size(size)) {
            val k = this.size.minDimension / 600f
            drawContext.canvas.save()
            drawContext.canvas.translate(this.size.width / 2, this.size.height / 2)
            drawContext.canvas.scale(k, k)
            if (sounding == null) rule(nowMinutes, night) else rule(sounding * 1440f / 1440f * 0f + (sounding * 1440f), night = false, bead = true)
            drawContext.canvas.restore()
        }
        Column(Modifier.size(size * 0.5f), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = androidx.compose.foundation.layout.Arrangement.Center) { center() }
    }
}

private fun DrawScope.limb(arabic: Typeface?) {
    val brass = Brush.linearGradient(BRASS, Offset(-300f, -300f), Offset(300f, 300f))
    drawCircle(brass, 298f)
    drawCircle(Color(0xFF5A3E0C), 298f, style = Stroke(2f))
    drawCircle(Color(0xCCFFF3C6), 296f, style = Stroke(1f))
    drawCircle(Color(0xFF6B4A10), 288f, style = Stroke(1.2f))
    val ink = Color(0xFF432A03)
    for (q in 0 until 96) {
        val d = q * 3.75f
        val r0 = if (q % 4 == 0) 274f else if (q % 2 == 0) 279f else 282f
        drawLine(ink, polar(r0, d), polar(287f, d), if (q % 4 == 0) 1.8f else 0.9f)
    }
    val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = ink.toArgb(); textSize = 15f; textAlign = Paint.Align.CENTER; typeface = arabic }
    for (h in 0 until 24 step 2) {
        val d = dialAngle(h * 60f)
        val p = polar(268f, d)
        var rot = ((d % 360) + 360) % 360
        if (rot in 90f..270f) rot -= 180
        drawContext.canvas.nativeCanvas.apply {
            save()
            rotate(rot, p.x, p.y)
            drawText(arabicNumber(if (h == 0) 24 else h), p.x, p.y + 5f, paint)
            restore()
        }
    }
    drawCircle(Color(0xFF5A3E0C), 261f, style = Stroke(2f))
}


private fun DrawScope.plate(rise: Float, dusk: Float) {
    drawCircle(Brush.radialGradient(listOf(Color(0xFF34458F), Color(0xFF1A2452), Color(0xFF0A0F29)), Offset(0f, -80f), 330f), 230f)
    val gold = Color(0xFFE8B83A)
    for (k in 1..8) drawCircle(gold.copy(alpha = .20f), 18f + k * 31f, Offset(0f, -96f + k * 15f), style = Stroke(.8f))
    val a = polar(230f, dialAngle(rise))
    val b = polar(230f, dialAngle(dusk))
    val horizon = Path().apply { moveTo(a.x, a.y); quadTo(0f, maxOf(a.y, b.y) + 70f, b.x, b.y) }
    val below = Path(horizon).apply { lineTo(b.x, 300f); lineTo(a.x, 300f); close() }
    drawContext.canvas.nativeCanvas.apply {
        save()
        clipPath(Path().apply { addCircle(0f, 0f, 230f, Path.Direction.CW) })
        drawPath(below, Paint().apply { color = 0x6B050818; style = Paint.Style.FILL })
        drawPath(horizon, Paint(Paint.ANTI_ALIAS_FLAG).apply { color = 0x9EE8B83A.toInt(); style = Paint.Style.STROKE; strokeWidth = 1.8f })
        restore()
    }
    drawLine(gold.copy(alpha = .22f), Offset(0f, -230f), Offset(0f, 230f), .8f)
    drawLine(gold.copy(alpha = .22f), Offset(-230f, 0f), Offset(230f, 0f), .8f)
}

private fun arcPath(r: Float, a0: Float, a1: Float): Pair<Offset, Float> = polar(r, a0) to ((a1 - a0) % 360 + 360) % 360

private fun DrawScope.arcStroke(r: Float, a0: Float, a1: Float, color: Color, width: Float) {
    val sweep = ((a1 - a0) % 360 + 360) % 360
    drawArc(color, a0 - 90f, sweep, false, Offset(-r, -r), androidx.compose.ui.geometry.Size(2 * r, 2 * r), style = Stroke(width))
}

private fun DrawScope.band(marks: List<Mark>, arabic: Typeface?) {
    drawCircle(Color(0xFF0F1637), 246f, style = Stroke(30f))
    val order = marks.filter { it.key in setOf("fajr", "rise", "dhuhr", "jumuah", "asr", "maghrib", "isha") }.sortedBy { it.minutes }
    val tone = mapOf("fajr" to 0xFF6C7FCB, "dhuhr" to 0xFF4D5C9C, "jumuah" to 0xFF4D5C9C, "asr" to 0xFF56649F, "maghrib" to 0xFF8A5F86, "isha" to 0xFF37417A)
    order.forEachIndexed { n, m ->
        val next = order[(n + 1) % order.size]
        val a0 = dialAngle(m.minutes)
        val a1 = dialAngle(next.minutes)
        val color = when {
            m.state == Mark.State.NOW -> Color(0xFFF2C44C)
            m.key == "rise" -> Color(0x593A4778)
            m.state == Mark.State.PAST -> Color(0x997A6330)
            else -> Color(tone[m.key] ?: 0xFF4D5C9C)
        }
        arcStroke(246f, a0 + .8f, a1 - .8f, color, 24f)
        val span = ((a1 - a0) % 360 + 360) % 360
        if (span >= 30 && m.key != "rise") {
            val mid = ((a0 + span / 2) % 360 + 360) % 360
            val flip = mid in 90f..270f
            val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
                this.color = (if (m.state == Mark.State.NOW) Color(0xFF3B2600) else Color(0xFFFFEFC4)).toArgb()
                textSize = 18f; textAlign = Paint.Align.CENTER; typeface = arabic
            }
            val path = Path().apply {
                val rect = android.graphics.RectF(-246f, -246f, 246f, 246f)
                if (flip) arcTo(rect, a0 + span - 90f, -span) else arcTo(rect, a0 - 90f, span)
            }
            drawContext.canvas.nativeCanvas.drawTextOnPath(m.arabic, path, 0f, 6f, paint)
        }
    }
    val gold = Brush.linearGradient(BRASS, Offset(-300f, -300f), Offset(300f, 300f))
    drawCircle(gold, 261f, style = Stroke(4f))
    drawCircle(gold, 231f, style = Stroke(5f))
    marks.forEach { m ->
        val p = polar(246f, dialAngle(m.minutes))
        when {
            m.key == "suhoor" || m.key == "imsak" -> { drawCircle(Color(0xFF0F1637), 5.5f, p); drawCircle(Color(0xFFFFE7A6), 5.5f, p, style = Stroke(2.5f)) }
            m.state == Mark.State.NEXT -> {
                drawCircle(Color(0xFFFFD76A), 22f, p, style = Stroke(3.5f))
                drawCircle(Color(0xFFFFD257), 12f, p)
                drawCircle(Color(0xFF5A3E0C), 12f, p, style = Stroke(1.5f))
            }
            m.key == "rise" -> { drawCircle(Color(0xFF2A356A), 6f, p); drawCircle(Color(0xFFC9D0EA), 6f, p, style = Stroke(2f)) }
            else -> { drawCircle(if (m.state == Mark.State.PAST) Color(0xFF8E7A4A) else Color(0xFFFFF4D6), 9f, p); drawCircle(Color(0xFF5A3E0C), 9f, p, style = Stroke(1.5f)) }
        }
    }
}

/** While the adhan plays, the band fills with the recording. */
private fun DrawScope.soundingBand(progress: Float) {
    drawCircle(Color(0xFF0F1637), 246f, style = Stroke(30f))
    arcStroke(246f, 0f, maxOf(1f, 360f * progress), Color(0xFFF2C44C), 22f)
    val gold = Brush.linearGradient(BRASS, Offset(-300f, -300f), Offset(300f, 300f))
    drawCircle(gold, 261f, style = Stroke(4f))
    drawCircle(gold, 231f, style = Stroke(5f))
}

private fun DrawScope.rule(nowMinutes: Float, night: Boolean, bead: Boolean = false) {
    val d = if (bead) nowMinutes / 4f else dialAngle(nowMinutes)
    val p = polar(if (night) 205f else 246f, d)
    if (!bead) rotate(d, Offset.Zero) {
        val brass = Brush.linearGradient(BRASS, Offset(-300f, -300f), Offset(300f, 300f))
        drawPath(androidx.compose.ui.graphics.Path().apply { moveTo(-5f, -166f); lineTo(-2f, -222f); lineTo(0f, -297f); lineTo(2f, -222f); lineTo(5f, -166f); close() }, brass)
        drawPath(androidx.compose.ui.graphics.Path().apply { moveTo(-3.5f, 168f); lineTo(-2f, 205f); quadraticTo(-12f, 214f, 0f, 229f); quadraticTo(12f, 214f, 2f, 205f); lineTo(3.5f, 168f); close() }, brass)
    }
    drawCircle(Color(0x29FFD257), 25f, p)
    if (night) {
        // a crescent alone, never a star
        val moon = androidx.compose.ui.graphics.Path().apply {
            addOval(androidx.compose.ui.geometry.Rect(p.x - 14.5f, p.y - 14.5f, p.x + 14.5f, p.y + 14.5f))
        }
        val bite = androidx.compose.ui.graphics.Path().apply {
            addOval(androidx.compose.ui.geometry.Rect(p.x - 6f, p.y - 17f, p.x + 18f, p.y + 7f))
        }
        val crescent = androidx.compose.ui.graphics.Path.combine(androidx.compose.ui.graphics.PathOperation.Difference, moon, bite)
        drawPath(crescent, Color(0xFFFFF1C2))
    } else {
        drawCircle(Brush.radialGradient(listOf(Color(0xFFFFF8DC), Color(0xFFFFD257), Color(0xFFB97F0E)), p + Offset(-4f, -4f), 16f), 13f, p)
        drawCircle(Color(0xFFFFF3C4), 13f, p, style = Stroke(2f))
    }
}

/** The countdown at the heart of the dial. */
@Composable
fun CountdownCore(label: String, big: String, small: String, sub: String, size: androidx.compose.ui.unit.Dp) {
    val s = size.value
    Text(label.uppercase(), color = Color(0xFFF2D58C), fontSize = maxOf(12f, s * .043f).sp, fontWeight = FontWeight.SemiBold, letterSpacing = 1.sp, textAlign = TextAlign.Center)
    val bigSize = com.muslimsalat.quest.core.CountdownFit.fontSize(s, big)
    Text(big, color = Color(0xFFFFE19A), fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = bigSize.sp, lineHeight = bigSize.sp, maxLines = 1, softWrap = false)
    if (small.isNotEmpty()) Text(small, color = Color(0xFFE8B83A), fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = (s * .085f).sp)
    Text(sub, color = Color(0xFFDDE2F3), fontSize = maxOf(11f, s * .037f).sp, textAlign = TextAlign.Center)
}
