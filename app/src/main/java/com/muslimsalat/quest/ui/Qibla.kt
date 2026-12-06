package com.muslimsalat.quest.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.muslimsalat.quest.core.Qibla
import com.muslimsalat.quest.data.AppState
import java.util.Locale

/** Bearing and distance to Makkah. A window app gets no head pose, so it cannot point into the room (SPEC section 9). */
@Composable
fun QiblaScreen(state: AppState, back: () -> Unit) {
    val meta = state.data?.meta
    val bearing = meta?.let { Qibla.bearing(it.latitude, it.longitude) }
    val km = meta?.let { Qibla.distanceToKaabaKm(it.latitude, it.longitude) }
    Page("Qibla", back) {
        Column(Modifier.padding(vertical = 24.dp), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(bearing?.let { String.format(Locale.US, "%.0f°", it) } ?: "—", style = Title.copy(fontSize = 64.sp), color = palette.goldText)
            Text("from true north", color = palette.muted)
            if (km != null) Text(String.format(Locale.US, "%,.0f km to Makkah", km), color = palette.ink)
        }
        Note("Your Quest has no compass, so a window cannot point into your room. Face this bearing using a compass, a prayer mat or the sun.")
    }
}
