package com.muslimsalat.quest.alarm

import android.app.AlarmManager
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import com.muslimsalat.quest.app

/** The alarms the app set for itself. */
class AlarmReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val app = context.app
        if (intent.action == FIRE) {
            intent.event()?.let { Alerts(app).fire(it, app.repo.current) }
            app.changed()
        }
    }

    companion object {
        const val FIRE = "com.muslimsalat.quest.FIRE"
    }
}

/** Alarms are forgotten at a restart and wrong after a clock change. This only puts them back. */
class SystemReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action !in ACTIONS) return
        val app = context.app
        app.changed()
        RefreshWorker.soon(app)
    }

    private companion object {
        val ACTIONS = setOf(
            Intent.ACTION_BOOT_COMPLETED,
            Intent.ACTION_MY_PACKAGE_REPLACED,
            Intent.ACTION_TIME_CHANGED,
            Intent.ACTION_TIMEZONE_CHANGED,
            AlarmManager.ACTION_SCHEDULE_EXACT_ALARM_PERMISSION_STATE_CHANGED,
        )
    }
}
