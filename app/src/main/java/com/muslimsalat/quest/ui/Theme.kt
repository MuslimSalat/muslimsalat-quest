package com.muslimsalat.quest.ui

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import com.muslimsalat.quest.R
import com.muslimsalat.quest.core.ThemeChoice

/** The approved palette: navy and cream, gold for the next thing. */
class Palette(
    val dark: Boolean,
    val bg: Color,
    val card: Color,
    val ink: Color,
    val muted: Color,
    val line: Color,
    val gold: Color,
    val goldText: Color,
    val onGold: Color,
    val success: Color,
    val danger: Color,
)

val DarkPalette = Palette(true, Color(0xFF10172E), Color(0x0FFFFFFF), Color(0xFFF3F1EA), Color(0xFFAEB6C8), Color(0x33F2C44C),
    Color(0xFFE8B83A), Color(0xFFF2C44C), Color(0xFF1A1400), Color(0xFF9BD3AA), Color(0xFFFFB3AB))
val LightPalette = Palette(false, Color(0xFFFBFAF6), Color(0xFFFFFFFF), Color(0xFF1F1D18), Color(0xFF5E5A50), Color(0xFFE7E2D6),
    Color(0xFFE8B83A), Color(0xFF7A5A0C), Color(0xFF1A1400), Color(0xFF1E5A2B), Color(0xFFB3261E))

val LocalPalette = staticCompositionLocalOf { DarkPalette }

val Fraunces = FontFamily(Font(R.font.fraunces, FontWeight.Normal), Font(R.font.fraunces, FontWeight.SemiBold))
val Inter = FontFamily(Font(R.font.inter, FontWeight.Normal), Font(R.font.inter, FontWeight.SemiBold))
val Amiri = FontFamily(Font(R.font.amiri_bold, FontWeight.Bold))

@Composable
fun MuslimSalatTheme(choice: ThemeChoice, content: @Composable () -> Unit) {
    val dark = when (choice) {
        ThemeChoice.DARK -> true
        ThemeChoice.LIGHT -> false
        ThemeChoice.SYSTEM -> isSystemInDarkTheme()
    }
    val p = if (dark) DarkPalette else LightPalette
    val scheme = (if (dark) darkColorScheme() else lightColorScheme()).copy(
        primary = p.gold, onPrimary = p.onGold, background = p.bg, surface = p.bg, onSurface = p.ink, onBackground = p.ink,
    )
    CompositionLocalProvider(LocalPalette provides p) {
        MaterialTheme(colorScheme = scheme, typography = MaterialTheme.typography.run {
            copy(bodyLarge = bodyLarge.copy(fontFamily = Inter), bodyMedium = bodyMedium.copy(fontFamily = Inter), labelLarge = labelLarge.copy(fontFamily = Inter))
        }, content = content)
    }
}

val palette: Palette @Composable get() = LocalPalette.current

val Title = TextStyle(fontFamily = Fraunces, fontWeight = FontWeight.SemiBold, fontSize = 24.sp)
