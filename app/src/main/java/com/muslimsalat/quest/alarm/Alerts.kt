package com.muslimsalat.quest.alarm

import android.content.Context
import androidx.core.content.ContextCompat
import androidx.core.content.edit
import com.muslimsalat.quest.core.AdhanAction
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.AlertDecision
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.core.EventKind
import com.muslimsalat.quest.core.Late
import com.muslimsalat.quest.data.AppState
import java.time.Duration
import java.time.Instant

/** What happens at the moment an alarm goes off. */
class Alerts(private val context: Context) {
    private val prefs = context.getSharedPreferences("fired", Context.MODE_PRIVATE)
    private val notifier = Notifier(context)

    /** Ids of the alerts that went off in time; the clock lists the rest as missed. */
    fun heard(): Set<String> = prefs.all.keys

    fun fire(event: AlarmEvent, state: AppState, now: Instant = Instant.now()) {
        // A headset that slept through the time must not call the prayer late.
        if (Late.tooLate(event, now)) return
        if (!firstTime(event.id, now)) return
        when (event.kind) {
            EventKind.REMINDER -> notifier.reminder(state, event)
            EventKind.SUHOOR -> chime(state, event) { notifier.suhoor(state, event) }
            EventKind.IMSAK -> chime(state, event) { notifier.imsak(state, event) }
            EventKind.PRAYER -> when (event.mode) {
                AlertMode.ADHAN -> adhan(event, state)
                AlertMode.CHIME -> chime(state, event) { notifier.prayer(state, event) }
                AlertMode.SILENT -> notifier.prayer(state, event)
                AlertMode.OFF -> Unit
            }
        }
    }

    /** With notifications refused, a chime still sounds, through the same media service as the adhan. */
    private fun chime(state: AppState, event: AlarmEvent, notice: () -> Unit) {
        notice()
        if (!notifier.allowed() && !Device.doNotDisturb(context)) start(event, state, chime = true)
    }

    private fun adhan(event: AlarmEvent, state: AppState) {
        when (AlertDecision.adhan(Device.doNotDisturb(context), Device.inCall(context))) {
            AdhanAction.PLAY -> start(event, state, chime = false)
            AdhanAction.QUIET -> notifier.quiet(state, event)
        }
    }

    private fun start(event: AlarmEvent, state: AppState, chime: Boolean) {
        try {
            ContextCompat.startForegroundService(context, AdhanService.play(context, event, preview = false, chime = chime))
        } catch (_: IllegalStateException) {
            // Android refused to start the service from the background: the notice stands.
            if (!chime) notifier.quiet(state, event)
        }
    }

    /** The same alert never sounds twice, however alarms are rebuilt around it. */
    private fun firstTime(id: String, now: Instant): Boolean {
        if (prefs.contains(id)) return false
        prefs.edit {
            prefs.all.filter { now.toEpochMilli() - (it.value as? Long ?: 0) > Duration.ofDays(3).toMillis() }.keys.forEach { remove(it) }
            putLong(id, now.toEpochMilli())
        }
        return true
    }
}
