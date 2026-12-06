package com.muslimsalat.quest.alarm

import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.ContentResolver
import android.content.Context
import android.media.AudioAttributes
import android.net.Uri
import com.muslimsalat.quest.R

object Channels {
    /** The adhan itself plays from the service; its notification makes no sound of its own. */
    const val ADHAN = "adhan"
    const val CHIME = "chime"
    const val SILENT = "silent"
    const val REMINDERS = "reminders"
    const val RAMADAN = "ramadan"
    const val INFO = "info"

    fun create(context: Context) {
        val manager = context.getSystemService(NotificationManager::class.java)
        val chime = Uri.parse("${ContentResolver.SCHEME_ANDROID_RESOURCE}://${context.packageName}/${R.raw.chime}")
        val sound = AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build()
        fun make(id: String, name: Int, importance: Int, ring: Boolean) {
            manager.createNotificationChannel(NotificationChannel(id, context.getString(name), importance).apply {
                setSound(if (ring) chime else null, sound)
                enableVibration(false)
            })
        }
        make(ADHAN, R.string.channel_adhan, NotificationManager.IMPORTANCE_LOW, false)
        make(CHIME, R.string.channel_chime, NotificationManager.IMPORTANCE_HIGH, true)
        make(SILENT, R.string.channel_silent, NotificationManager.IMPORTANCE_DEFAULT, false)
        make(REMINDERS, R.string.channel_reminders, NotificationManager.IMPORTANCE_DEFAULT, false)
        make(RAMADAN, R.string.channel_ramadan, NotificationManager.IMPORTANCE_HIGH, true)
        make(INFO, R.string.channel_info, NotificationManager.IMPORTANCE_LOW, false)
    }
}
