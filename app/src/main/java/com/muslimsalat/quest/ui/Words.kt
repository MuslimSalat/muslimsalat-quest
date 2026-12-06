package com.muslimsalat.quest.ui

import android.content.Context
import android.text.format.DateFormat
import com.muslimsalat.quest.R
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.Prayer
import com.muslimsalat.quest.core.Settings
import com.muslimsalat.quest.core.TimeFormat
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale

/** Words and clock times, as the design words them. */
object Words {
    fun use24(context: Context, settings: Settings) = when (settings.timeFormat) {
        TimeFormat.H24 -> true
        TimeFormat.H12 -> false
        TimeFormat.SYSTEM -> DateFormat.is24HourFormat(context)
    }

    /** "1:37 pm" or "13:37", in the place's own time zone. */
    fun time(context: Context, settings: Settings, at: Instant, zone: ZoneId): String {
        val local = at.atZone(zone)
        return if (use24(context, settings)) {
            DateTimeFormatter.ofPattern("HH:mm", Locale.ROOT).format(local)
        } else {
            val h = local.hour % 12
            String.format(Locale.ROOT, "%d:%02d %s", if (h == 0) 12 else h, local.minute, if (local.hour < 12) "am" else "pm")
        }
    }

    fun prayer(context: Context, prayer: Prayer, jumuah: Boolean = false, iftar: Boolean = false): String = context.getString(
        when {
            iftar -> R.string.prayer_iftar
            jumuah -> R.string.prayer_jumuah
            prayer == Prayer.FAJR -> R.string.prayer_fajr
            prayer == Prayer.SUNRISE -> R.string.prayer_sunrise
            prayer == Prayer.DHUHR -> R.string.prayer_dhuhr
            prayer == Prayer.ASR -> R.string.prayer_asr
            prayer == Prayer.MAGHRIB -> R.string.prayer_maghrib
            else -> R.string.prayer_isha
        },
    )

    fun name(context: Context, event: AlarmEvent) = prayer(context, event.prayer, event.jumuah, event.iftar)
}
