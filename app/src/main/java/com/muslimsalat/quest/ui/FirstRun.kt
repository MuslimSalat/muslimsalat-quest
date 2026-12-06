package com.muslimsalat.quest.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.muslimsalat.quest.app
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.data.AppState
import android.Manifest
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts

/** Three steps, never blocking on the network: welcome, place, alerts. Method and Asr stay automatic. */
@Composable
fun FirstRun(state: AppState) {
    val app = LocalContext.current.app
    var step by remember { mutableIntStateOf(if (state.settings.placeQuery() != null) 2 else 0) }
    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }
    when (step) {
        0 -> Column(Modifier.fillMaxSize().padding(32.dp), verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
            Text("A prayer clock for your room", style = Title.copy(fontSize = 30.sp), color = palette.ink, textAlign = TextAlign.Center)
            Text("Put it on a wall or over your desk. It counts down to the next prayer and calls the adhan while your Quest is awake.", color = palette.muted, textAlign = TextAlign.Center, modifier = Modifier.padding(vertical = 16.dp))
            GoldButton("Set it up") { step = 1 }
        }
        1 -> LocationScreen(state, back = { step = 0 }, onDone = { step = 2 })
        else -> Page("How should it call you?", null, foot = {
            GoldButton("Place my clock") {
                if (!com.muslimsalat.quest.alarm.Notifier(app).allowed()) ask.launch(Manifest.permission.POST_NOTIFICATIONS)
                app.repo.heardSince = System.currentTimeMillis()
                app.repo.update { it.copy(setupDone = true) }
                app.changed()
            }
        }) {
            Card {
                Item("Adhan", sub = "The call to prayer, with Stop", selected = state.settings.mode(com.muslimsalat.quest.core.Prayer.FAJR) == AlertMode.ADHAN, onClick = { app.repo.update { it.withAllModes(AlertMode.ADHAN) } })
                Item("Chime", sub = "A short ring", selected = state.settings.mode(com.muslimsalat.quest.core.Prayer.FAJR) == AlertMode.CHIME, onClick = { app.repo.update { it.withAllModes(AlertMode.CHIME) } })
                Item("Silent notice", sub = "A pop-up, no sound", selected = state.settings.mode(com.muslimsalat.quest.core.Prayer.FAJR) == AlertMode.SILENT, onClick = { app.repo.update { it.withAllModes(AlertMode.SILENT) } })
            }
            Note("Sounds only while your Quest is awake. Off your head and asleep, nothing can sound.")
        }
    }
}

