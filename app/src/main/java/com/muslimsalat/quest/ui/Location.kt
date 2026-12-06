package com.muslimsalat.quest.ui

import android.Manifest
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.unit.dp
import com.muslimsalat.quest.app
import com.muslimsalat.quest.core.SavedPlace
import com.muslimsalat.quest.core.TimesData
import com.muslimsalat.quest.data.AppState
import com.muslimsalat.quest.data.Lookup
import com.muslimsalat.quest.device.DeviceLocation
import kotlinx.coroutines.launch

/** Location: automatic from Wi-Fi, or a searched city, with saved places. */
@Composable
fun LocationScreen(state: AppState, back: () -> Unit, onDone: (() -> Unit)? = null) {
    val context = LocalContext.current
    val app = context.app
    val scope = rememberCoroutineScope()
    var query by remember { mutableStateOf("") }
    var found by remember { mutableStateOf<TimesData?>(null) }
    var message by remember { mutableStateOf<String?>(null) }
    var denied by remember { mutableStateOf(false) }
    val s = state.settings

    fun search() {
        if (query.isBlank()) return
        scope.launch {
            when (val r = app.repo.lookUp(query)) {
                is Lookup.Found -> { found = r.data; message = null }
                Lookup.NotFound -> { found = null; message = "No place found for \"$query\". Check the spelling, or add the country: \"Manchester, UK\"." }
                Lookup.Offline -> { found = null; message = "Could not reach muslimsalat.com. Check the internet and try again." }
            }
        }
    }
    suspend fun useDevice() {
        val here = DeviceLocation.current(context)
        if (here == null) message = "Your Quest could not find an approximate place. Search for a city instead."
        else { app.repo.useDevice(here.latitude, here.longitude); app.changed(); onDone?.invoke() ?: back() }
    }
    val ask = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { ok ->
        denied = !ok
        if (ok) scope.launch { useDevice() }
    }

    Page("Where are you?", back) {
        if (denied) Note("Location is off for MuslimSalat. Search for your city instead; you can allow location later in Quest settings.", warn = true)
        else Note("Your Quest finds an approximate place from Wi-Fi. It is sent to muslimsalat.com only to get prayer times.")
        if (!denied) GoldButton("Use my location") {
            if (DeviceLocation.allowed(context)) scope.launch { useDevice() } else ask.launch(Manifest.permission.ACCESS_COARSE_LOCATION)
        }
        OutlinedTextField(
            query, { query = it }, Modifier.fillMaxWidth(), singleLine = true, label = { Text("City or town") },
            keyboardOptions = KeyboardOptions(imeAction = ImeAction.Search), keyboardActions = KeyboardActions(onSearch = { search() }),
        )
        OutlineButton("Search for a city") { search() }
        message?.let { Note(it, warn = true) }
        found?.let { d ->
            val m = d.meta
            Card {
                Item(m.city, sub = listOf(m.state, m.country).filter { it.isNotBlank() && it != m.city }.joinToString(", "), chevron = false)
                Text("Times: ${m.methodName}", Modifier.padding(16.dp), color = palette.muted)
            }
            GoldButton("Use this place") {
                val place = SavedPlace(query.trim(), m.city, m.state, m.country)
                app.repo.update { it.copy(automaticLocation = false, chosenPlace = place, savedPlaces = (listOf(place) + it.savedPlaces.filter { p -> p.query != place.query }).take(8)) }
                app.changed(); onDone?.invoke() ?: back()
            }
        }
        if (s.savedPlaces.isNotEmpty()) {
            Group("Saved places")
            Card {
                s.savedPlaces.forEach { p ->
                    Item(p.city.ifBlank { p.query }, sub = p.region, selected = !s.automaticLocation && s.chosenPlace?.query == p.query, onClick = {
                        app.repo.update { it.copy(automaticLocation = false, chosenPlace = p) }; app.changed()
                    })
                }
            }
        }
    }
}
