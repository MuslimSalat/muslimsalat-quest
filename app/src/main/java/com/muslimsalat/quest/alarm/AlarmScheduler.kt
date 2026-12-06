package com.muslimsalat.quest.alarm

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.core.content.edit
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.EventKind
import com.muslimsalat.quest.core.Schedule
import com.muslimsalat.quest.data.AppState
import com.muslimsalat.quest.ui.MainActivity
import java.time.Duration
import java.time.Instant
import java.time.temporal.ChronoUnit

/**
 * Keeps the next few days of alerts in Android's alarm clock, worked out from the saved
 * times: nothing here needs the network. Rebuilt after every alert, change, restart or update.
 */
class AlarmScheduler(private val context: Context) {
    private val prefs = context.getSharedPreferences("alarms", Context.MODE_PRIVATE)
    private val alarms = context.getSystemService(AlarmManager::class.java)

    @Synchronized
    fun reschedule(state: AppState, now: Instant = Instant.now()): List<AlarmEvent> {
        val data = state.data
        val events = if (state.settings.setupDone && data != null) Schedule.events(data, state.settings, now, now.plus(HORIZON)) else emptyList()
        val ids = events.map { it.id }.toSet()
        for (old in prefs.getStringSet(IDS, emptySet()).orEmpty() - ids) cancel(old)
        events.forEach(::set)
        prefs.edit { putStringSet(IDS, ids) }
        if (state.settings.setupDone && data != null && ChronoUnit.DAYS.between(data.dateAt(now), data.lastDate) <= 2) {
            Notifier(context).timesRunningOut()
        }
        return events
    }

    private fun intent(id: String) =
        Intent(context, AlarmReceiver::class.java).setAction(AlarmReceiver.FIRE).setData(Uri.parse("ms://alarm/$id"))

    private fun set(event: AlarmEvent) {
        val fire = PendingIntent.getBroadcast(context, 0, intent(event.id).putEvent(event), Notifier.IMMUTABLE)
        val at = event.at.toEpochMilli()
        try {
            when {
                !Device.exactAlarms(context) -> alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, fire)
                event.kind == EventKind.PRAYER ->
                    // An alarm clock is never delayed by Doze and may start the adhan service.
                    alarms.setAlarmClock(AlarmManager.AlarmClockInfo(at, show()), fire)
                else -> alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, fire)
            }
        } catch (_: SecurityException) {
            alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, fire)
        }
    }

    private fun show() = PendingIntent.getActivity(context, 5, Intent(context, MainActivity::class.java), Notifier.IMMUTABLE)

    private fun cancel(id: String) {
        val pending = PendingIntent.getBroadcast(context, 0, intent(id), PendingIntent.FLAG_NO_CREATE or PendingIntent.FLAG_IMMUTABLE)
        if (pending != null) {
            alarms.cancel(pending)
            pending.cancel()
        }
    }

    companion object {
        val HORIZON: Duration = Duration.ofHours(72)
        private const val IDS = "ids"
    }
}
