package com.muslimsalat.quest.core

import java.time.DayOfWeek
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.temporal.ChronoUnit

/** In order of importance: when two fall in the same minute, the earlier kind is the one that sounds. */
enum class EventKind { PRAYER, IMSAK, SUHOOR, REMINDER }

data class AlarmEvent(
    val at: Instant,
    val kind: EventKind,
    val prayer: Prayer,
    val date: LocalDate,
    val mode: AlertMode,
    /** The Maghrib alert in Ramadan, relabelled "Iftar — Maghrib". There is no second Iftar alert. */
    val iftar: Boolean = false,
    /** Dhuhr on a Friday. */
    val jumuah: Boolean = false,
    val minutesBefore: Int = 0,
) {
    val id: String
        get() = "ms.$date.${prayer.key}" + when (kind) {
            EventKind.PRAYER -> ""
            EventKind.REMINDER -> ".pre"
            EventKind.SUHOOR -> ".suhoor"
            EventKind.IMSAK -> ".imsak"
        }
}

fun isJumuah(date: LocalDate, prayer: Prayer) = prayer == Prayer.DHUHR && date.dayOfWeek == DayOfWeek.FRIDAY

object Schedule {
    /** Every alert due after [from] and no later than [to], in time order. */
    fun events(data: TimesData, settings: Settings, from: Instant, to: Instant): List<AlarmEvent> {
        val first = data.dateAt(from).minusDays(2)
        val last = data.dateAt(to).plusDays(1)
        val all = data.days.values
            .filter { it.date in first..last }
            .flatMap { eventsFor(data, settings, it) }
            .filter { it.at > from && it.at <= to }
        // One alert per minute: Isha can equal the next Fajr.
        return all.groupBy { it.at.truncatedTo(ChronoUnit.MINUTES) }
            .values
            .map { same -> same.minWith(compareBy<AlarmEvent> { it.kind.ordinal }.thenBy { it.prayer.ordinal }) }
            .sortedBy { it.at }
    }

    private fun eventsFor(data: TimesData, settings: Settings, day: DayTimes): List<AlarmEvent> {
        val ramadan = Ramadan.day(data, day.date, settings.hijriAdjust) != null
        val out = mutableListOf<AlarmEvent>()
        for (prayer in Prayer.entries) {
            val mode = settings.mode(prayer)
            if (mode == AlertMode.OFF) continue
            val at = day.time(prayer)?.let { data.instant(it) } ?: continue
            val iftar = ramadan && prayer == Prayer.MAGHRIB
            val jumuah = isJumuah(day.date, prayer)
            out += AlarmEvent(at, EventKind.PRAYER, prayer, day.date, mode, iftar, jumuah)
            if (settings.reminderMinutes > 0 && prayer.isPrayer) {
                out += AlarmEvent(
                    at.minusSeconds(settings.reminderMinutes * 60L), EventKind.REMINDER, prayer, day.date,
                    AlertMode.SILENT, iftar, jumuah, settings.reminderMinutes,
                )
            }
        }
        val fajr = day.fajr
        if (ramadan && fajr != null) {
            // Suhoor and Imsak are reminders only: the Fajr adhan itself marks the end of suhoor.
            // Where Imsak is Fajr there is one alert, and the Suhoor reminder counts back from it.
            val imsak = day.imsak?.takeIf { it.isBefore(fajr) }
            if (settings.suhoorMinutes > 0) {
                out += AlarmEvent(
                    data.instant(imsak ?: fajr).minusSeconds(settings.suhoorMinutes * 60L), EventKind.SUHOOR,
                    Prayer.FAJR, day.date, AlertMode.CHIME, minutesBefore = settings.suhoorMinutes,
                )
            }
            if (settings.imsakAlert && imsak != null) {
                out += AlarmEvent(data.instant(imsak), EventKind.IMSAK, Prayer.FAJR, day.date, AlertMode.CHIME)
            }
        }
        return out
    }
}

/** A sleeping headset delivers alarms late; a late adhan would mislead. */
object Late {
    /** Later than this, nothing plays and the clock lists what passed instead. */
    val LIMIT: Duration = Duration.ofMinutes(5)

    fun tooLate(event: AlarmEvent, now: Instant) = Duration.between(event.at, now) > LIMIT

    /** How far back the clock looks for prayers that passed unheard. */
    val LOOK_BACK: Duration = Duration.ofHours(18)

    /**
     * Prayers that should have called since [since] and never did. [heard] holds the ids of the
     * alerts that went off in time.
     */
    fun missed(data: TimesData, settings: Settings, since: Instant, heard: Set<String>, now: Instant): List<AlarmEvent> {
        val from = maxOf(since, now.minus(LOOK_BACK))
        val to = now.minus(LIMIT)
        if (!from.isBefore(to)) return emptyList()
        return Schedule.events(data, settings, from, to)
            .filter { it.kind == EventKind.PRAYER && it.prayer.isPrayer && it.mode != AlertMode.SILENT && it.id !in heard }
    }
}
