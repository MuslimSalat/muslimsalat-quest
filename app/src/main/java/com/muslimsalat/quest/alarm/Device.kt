package com.muslimsalat.quest.alarm

import android.app.AlarmManager
import android.app.NotificationManager
import android.content.Context
import android.media.AudioManager
import android.os.Build

object Device {
    /** Whether Android lets the app ring at the exact minute. */
    fun exactAlarms(context: Context) =
        Build.VERSION.SDK_INT < 31 || context.getSystemService(AlarmManager::class.java).canScheduleExactAlarms()

    /** Reading the Do Not Disturb state needs no special permission; changing it does, and this app never does. */
    fun doNotDisturb(context: Context): Boolean {
        val filter = context.getSystemService(NotificationManager::class.java).currentInterruptionFilter
        return filter != NotificationManager.INTERRUPTION_FILTER_ALL && filter != NotificationManager.INTERRUPTION_FILTER_UNKNOWN
    }

    fun inCall(context: Context) = context.getSystemService(AudioManager::class.java).mode != AudioManager.MODE_NORMAL
}
