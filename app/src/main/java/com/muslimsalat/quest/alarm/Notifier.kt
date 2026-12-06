package com.muslimsalat.quest.alarm

import android.Manifest
import android.app.Notification
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import com.muslimsalat.quest.R
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.data.AppState
import com.muslimsalat.quest.ui.MainActivity
import com.muslimsalat.quest.ui.Words
import java.time.ZoneId

/** Every notification the app shows, worded as in the approved design. */
class Notifier(private val context: Context) {
    private val manager = NotificationManagerCompat.from(context)

    fun allowed() = ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) == PackageManager.PERMISSION_GRANTED

    private fun show(id: Int, notification: Notification) {
        if (!allowed()) return
        try {
            manager.notify(id, notification)
        } catch (_: SecurityException) {
            // The permission was taken away between the check and now.
        }
    }

    fun cancel(id: Int) = manager.cancel(id)

    private fun builder(channel: String) = NotificationCompat.Builder(context, channel)
        .setSmallIcon(R.drawable.ic_notification)
        .setColor(ContextCompat.getColor(context, R.color.gold))
        .setAutoCancel(true)
        .setContentIntent(open())

    /** Opening the app from a notification also stops an adhan that is playing. */
    fun open(): PendingIntent = PendingIntent.getActivity(
        context, 0,
        Intent(context, MainActivity::class.java).setData(Uri.parse("ms://open")).putExtra(MainActivity.EXTRA_STOP, true)
            .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP),
        IMMUTABLE,
    )

    private fun play(event: AlarmEvent): PendingIntent =
        PendingIntent.getForegroundService(context, 1, AdhanService.play(context, event, preview = true), IMMUTABLE)

    private fun clock(state: AppState, event: AlarmEvent) =
        Words.time(context, state.settings, event.at, state.data?.meta?.zone ?: ZoneId.systemDefault())

    private fun place(state: AppState) = state.data?.meta?.city.orEmpty()

    fun prayer(state: AppState, event: AlarmEvent) {
        val ring = event.mode == AlertMode.CHIME
        show(id(event), builder(if (ring) Channels.CHIME else Channels.SILENT)
            .setContentTitle(context.getString(R.string.title_prayer_at, Words.name(context, event), clock(state, event)))
            .setContentText(place(state)).setCategory(NotificationCompat.CATEGORY_ALARM).build())
    }

    fun reminder(state: AppState, event: AlarmEvent) = show(id(event), builder(Channels.REMINDERS)
        .setContentTitle(context.getString(R.string.title_prayer_in, Words.name(context, event), event.minutesBefore))
        .setContentText(context.getString(R.string.text_prayer_is_at, Words.name(context, event), clock(state, event))).build())

    fun suhoor(state: AppState, event: AlarmEvent) {
        val fajr = state.data?.days?.get(event.date)?.fajr?.let { state.data.instant(it) }
        val imsak = state.data?.days?.get(event.date)?.imsak?.let { state.data.instant(it) }
        val zone = state.data?.meta?.zone ?: ZoneId.systemDefault()
        val text = if (imsak != null && imsak != fajr) {
            context.getString(R.string.text_suhoor_imsak, Words.time(context, state.settings, imsak, zone), Words.time(context, state.settings, fajr ?: imsak, zone))
        } else {
            context.getString(R.string.text_suhoor_fajr, Words.time(context, state.settings, fajr ?: event.at, zone))
        }
        show(SUHOOR_ID, builder(Channels.RAMADAN).setContentTitle(context.getString(R.string.title_suhoor)).setContentText(text).build())
    }

    fun imsak(state: AppState, event: AlarmEvent) {
        val fajr = state.data?.days?.get(event.date)?.fajr?.let { state.data.instant(it) } ?: event.at
        show(id(event), builder(Channels.RAMADAN).setContentTitle(context.getString(R.string.title_imsak))
            .setContentText(context.getString(R.string.text_imsak, Words.time(context, state.settings, fajr, state.data?.meta?.zone ?: ZoneId.systemDefault()))).build())
    }

    /** The adhan is playing: Stop is on the notification and in the system media controls. */
    fun playing(state: AppState, event: AlarmEvent): Notification = builder(Channels.ADHAN)
        .setContentTitle(context.getString(R.string.title_adhan_playing, Words.name(context, event)))
        .setContentText(context.getString(R.string.text_adhan_playing))
        .setOngoing(true).setAutoCancel(false)
        .addAction(0, context.getString(R.string.stop), PendingIntent.getService(context, 2, AdhanService.stop(context), IMMUTABLE))
        .build()

    /** Do Not Disturb is on: the adhan is not played, and the notice says why. */
    fun quiet(state: AppState, event: AlarmEvent) = show(id(event), builder(Channels.SILENT)
        .setContentTitle(context.getString(R.string.title_prayer_at, Words.name(context, event), clock(state, event)))
        .setContentText(context.getString(R.string.text_dnd))
        .addAction(0, context.getString(R.string.play_now), play(event)).build())

    fun played(state: AppState, event: AlarmEvent) = show(id(event), builder(Channels.INFO)
        .setContentTitle(context.getString(R.string.title_prayer_at, Words.name(context, event), clock(state, event)))
        .setContentText(place(state)).build())

    fun timesRunningOut() = show(EXPIRY_ID, builder(Channels.INFO)
        .setContentTitle(context.getString(R.string.title_open_app)).setContentText(context.getString(R.string.text_times_running_out)).build())

    companion object {
        const val IMMUTABLE = PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT
        const val PLAYING_ID = 1
        const val SUHOOR_ID = 2
        const val EXPIRY_ID = 3
        fun id(event: AlarmEvent) = 100 + (event.id.hashCode() and 0xFFFF)
    }
}
