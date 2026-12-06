package com.muslimsalat.quest

import com.muslimsalat.quest.core.AdhanAction
import com.muslimsalat.quest.core.AlertDecision
import com.muslimsalat.quest.core.AlertMode
import com.muslimsalat.quest.core.ApiParser
import com.muslimsalat.quest.core.AsrChoice
import com.muslimsalat.quest.core.Banner
import com.muslimsalat.quest.core.Banners
import com.muslimsalat.quest.core.CacheInfo
import com.muslimsalat.quest.core.EventKind
import com.muslimsalat.quest.core.Face
import com.muslimsalat.quest.core.Fetch
import com.muslimsalat.quest.core.Late
import com.muslimsalat.quest.core.ParseResult
import com.muslimsalat.quest.core.Prayer
import com.muslimsalat.quest.core.Qibla
import com.muslimsalat.quest.core.Ramadan
import com.muslimsalat.quest.core.Recording
import com.muslimsalat.quest.core.recording
import com.muslimsalat.quest.core.RowType
import com.muslimsalat.quest.core.SavedPlace
import com.muslimsalat.quest.core.Schedule
import com.muslimsalat.quest.core.Settings
import com.muslimsalat.quest.core.SettingsJson
import com.muslimsalat.quest.core.Sun
import com.muslimsalat.quest.core.TimesData
import com.muslimsalat.quest.core.Today
import com.muslimsalat.quest.core.UpdateMemory
import com.muslimsalat.quest.core.Updates
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.ZoneId

private fun item(date: String, hijri: String, imsak: String? = null, fajr: String = "5:27 am") = """
    {"date_for":"$date","fajr":"$fajr","shurooq":"7:04 am","dhuhr":"12:19 pm","asr":"2:53 pm",
     "maghrib":"5:25 pm","isha":"6:54 pm","hijri_date":"$hijri"${imsak?.let { ""","imsak":"$it","iftar":"5:25 pm"""" }.orEmpty()}}
"""

private fun body(vararg items: String, zone: String = "Europe/London", city: String = "London") = """
    {"status_valid":1,"qibla_direction":"118.99","latitude":"51.5074","longitude":"-0.1278","city":"$city",
     "state":"England","country":"United Kingdom","country_code":"GB","timezone_name":"$zone",
     "prayer_method_id":"1","prayer_method_name":"Regent's Park Mosque","items":[${items.joinToString(",")}]}
"""

private fun data(vararg items: String, zone: String = "Europe/London"): TimesData =
    (ApiParser.parse(body(*items, zone = zone)) as ParseResult.Ok).data

/** Friday 19 February 2027 is 12 Ramadan 1448; Imsak given before Fajr. */
private val ramadan = data(
    item("2027-2-18", "1448-9-11", "5:17 am"),
    item("2027-2-19", "1448-9-12", "5:17 am"),
    item("2027-2-20", "1448-9-13", "5:17 am"),
)
private val ordinary = data(
    item("2026-12-6", "1448-6-26"),
    item("2026-12-7", "1448-6-27"),
    item("2026-12-8", "1448-6-28"),
)
private val london = ZoneId.of("Europe/London")
private fun at(text: String, zone: ZoneId = london): Instant = LocalDateTime.parse(text).atZone(zone).toInstant()
private val placed = Settings(setupDone = true, chosenPlace = SavedPlace("london", "London", "England", "United Kingdom"))

class ParseTest {
    @Test fun readsUnpaddedDatesAndClockTimes() {
        val day = ordinary.days.getValue(LocalDate.of(2026, 12, 6))
        assertEquals(LocalDateTime.of(2026, 12, 6, 12, 19), day.dhuhr)
        assertEquals(LocalDateTime.of(2026, 12, 6, 17, 25), day.maghrib)
    }

    @Test fun anUnknownPlaceIsNotAnError() {
        val answer = ApiParser.parse("""{"status_valid":0,"status_error":{"invalid_query":"nowhere"}}""")
        assertTrue(answer is ParseResult.NotFound)
        assertEquals(ParseResult.Invalid, ApiParser.parse("<html>"))
    }

    @Test fun sendsNoMethodOrAsrUnlessChosen() {
        val plain = Fetch.monthUrl("https://x", placed, LocalDate.of(2026, 12, 6))!!
        assertEquals("https://x/london/monthly.json?date=2026-12-06&ramadan=1", plain)
        val chosen = Fetch.monthUrl("https://x", placed.copy(method = "5", asr = AsrChoice.HANAFI), LocalDate.of(2026, 12, 6))!!
        assertTrue(chosen.endsWith("&method=5&asr=hanafi"))
        val here = placed.copy(automaticLocation = true, deviceLat = 51.50741, deviceLng = -0.12776)
        assertTrue(Fetch.monthUrl("https://x", here, LocalDate.of(2026, 12, 6))!!.startsWith("https://x/51.5074,-0.1278/"))
    }

    @Test fun refetchesForNewDataVersionPlaceOrZone() {
        val now = at("2026-12-06T09:00")
        val month = data(*(1..31).map { item("2026-12-$it", "1448-6-1") }.toTypedArray(), item("2027-1-31", "1448-8-1"))
        val info = CacheInfo(placed.requestKey()!!, now, "1", "Europe/London")
        assertEquals(false, Fetch.needed(info, month, placed, "1", "Europe/London", now))
        assertTrue(Fetch.needed(info, month, placed, "2", "Europe/London", now))
        assertTrue(Fetch.needed(info, month, placed, "1", "Asia/Jakarta", now))
        assertTrue(Fetch.needed(info, month, placed.copy(method = "3"), "1", "Europe/London", now))
        assertTrue(Fetch.needed(info, month, placed, "1", "Europe/London", at("2027-01-20T09:00")))
    }
}

class TimeZoneTest {
    @Test fun alertsUseThePlacesClockNotTheDevices() {
        val jakarta = data(item("2026-12-6", "1448-6-26"), zone = "Asia/Jakarta")
        val events = Schedule.events(jakarta, placed, at("2026-12-06T00:00", ZoneId.of("Asia/Jakarta")), at("2026-12-06T23:59", ZoneId.of("Asia/Jakarta")))
        assertEquals(Instant.parse("2026-12-05T22:27:00Z"), events.first().at)
    }

    @Test fun summerTimeKeepsWallClockTimes() {
        val spring = data(item("2027-3-27", "1448-10-18"), item("2027-3-28", "1448-10-19"))
        assertEquals(Instant.parse("2027-03-27T12:19:00Z"), spring.instant(LocalDate.of(2027, 3, 27), Prayer.DHUHR))
        assertEquals(Instant.parse("2027-03-28T11:19:00Z"), spring.instant(LocalDate.of(2027, 3, 28), Prayer.DHUHR))
    }
}

class ScheduleTest {
    private fun dayOf(d: TimesData, settings: Settings, date: String) =
        Schedule.events(d, settings, at("${date}T00:00"), at("${date}T23:59"))

    @Test fun sunriseIsOffByDefaultAndNeverAnAdhan() {
        assertEquals(5, dayOf(ordinary, placed, "2026-12-06").size)
        val asked = dayOf(ordinary, placed.withMode(Prayer.SUNRISE, AlertMode.ADHAN), "2026-12-06")
        assertEquals(AlertMode.SILENT, asked.single { it.prayer == Prayer.SUNRISE }.mode)
    }

    @Test fun offAndSetAll() {
        assertEquals(0, dayOf(ordinary, placed.withAllModes(AlertMode.OFF), "2026-12-06").size)
        assertTrue(dayOf(ordinary, placed.withAllModes(AlertMode.CHIME), "2026-12-06").all { it.mode == AlertMode.CHIME })
    }

    @Test fun reminderComesBeforeAndIsNeverAnAdhan() {
        val events = dayOf(ordinary, placed.copy(reminderMinutes = 10), "2026-12-06")
        val reminders = events.filter { it.kind == EventKind.REMINDER }
        assertEquals(5, reminders.size)
        assertTrue(reminders.all { it.mode == AlertMode.SILENT })
        assertEquals(at("2026-12-06T12:09"), reminders.first { it.prayer == Prayer.DHUHR }.at)
    }

    @Test fun onlyTheFajrPrayerPlaysTheFajrRecording() {
        val plain = dayOf(ordinary, placed.copy(reminderMinutes = 10), "2026-12-06")
        for (e in plain) {
            val expected = if (e.kind == EventKind.PRAYER && e.prayer == Prayer.FAJR) Recording.FAJR else Recording.STANDARD
            assertEquals("${e.id}", expected, e.recording())
        }
        assertEquals(1, plain.count { it.recording() == Recording.FAJR })
        // The Suhoor and Imsak chimes belong to Fajr's date but are not the adhan.
        val chimes = dayOf(ramadan, placed, "2027-02-19").filter { it.kind == EventKind.SUHOOR || it.kind == EventKind.IMSAK }
        assertTrue(chimes.isNotEmpty() && chimes.all { it.recording() == Recording.STANDARD })
    }

    @Test fun fridayDhuhrIsJumuah() {
        assertTrue(dayOf(ramadan, placed, "2027-02-19").single { it.prayer == Prayer.DHUHR }.jumuah)
        assertTrue(dayOf(ramadan, placed, "2027-02-18").none { it.jumuah })
    }

    @Test fun ramadanTurnsItselfOnAndIftarIsTheOneMaghribAlert() {
        val events = dayOf(ramadan, placed, "2027-02-19")
        assertEquals(1, events.count { it.at == at("2027-02-19T17:25") })
        val maghrib = events.single { it.prayer == Prayer.MAGHRIB }
        assertTrue(maghrib.iftar)
        assertEquals(AlertMode.ADHAN, maghrib.mode)
        assertEquals(at("2027-02-19T04:47"), events.single { it.kind == EventKind.SUHOOR }.at)
        assertEquals(AlertMode.CHIME, events.single { it.kind == EventKind.SUHOOR }.mode)
        assertEquals(at("2027-02-19T05:17"), events.single { it.kind == EventKind.IMSAK }.at)
        assertTrue(dayOf(ordinary, placed, "2026-12-06").none { it.iftar || it.kind != EventKind.PRAYER })
    }

    @Test fun imsakAtFajrIsOneAlertAndSuhoorCountsBackFromIt() {
        val same = data(item("2027-2-19", "1448-9-12", "5:27 am"))
        val events = dayOf(same, placed, "2027-02-19")
        assertTrue(events.none { it.kind == EventKind.IMSAK })
        assertEquals(at("2027-02-19T04:57"), events.single { it.kind == EventKind.SUHOOR }.at)
        val rows = Today.view(same, placed, at("2027-02-19T03:00"))!!.rows
        assertTrue(rows.none { it.type == RowType.IMSAK })
        assertTrue(rows.single { it.type == RowType.PRAYER && it.prayer == Prayer.FAJR }.endsSuhoor)
    }

    @Test fun hijriAdjustmentMovesRamadan() {
        assertEquals(12, Ramadan.day(ramadan, LocalDate.of(2027, 2, 19), 0))
        assertEquals(13, Ramadan.day(ramadan, LocalDate.of(2027, 2, 19), 1))
        assertEquals(10, Ramadan.day(ramadan, LocalDate.of(2027, 2, 19), -2))
        val last = data(item("2027-3-9", "1448-9-30"))
        assertNull(Ramadan.day(last, LocalDate.of(2027, 3, 9), 1))
    }

    @Test fun twoAlertsInOneMinuteSoundOnce() {
        val polar = data(
            """{"date_for":"2026-6-1","fajr":"12:00 am","shurooq":"1:00 am","dhuhr":"12:00 pm","asr":"6:00 pm","maghrib":"11:00 pm","isha":"12:00 am","hijri_date":"1447-12-15"}""",
            """{"date_for":"2026-6-2","fajr":"12:00 am","shurooq":"1:00 am","dhuhr":"12:00 pm","asr":"6:00 pm","maghrib":"11:00 pm","isha":"12:00 am","hijri_date":"1447-12-16"}""",
        )
        val events = Schedule.events(polar, placed, at("2026-06-01T12:00"), at("2026-06-02T01:00"))
        assertEquals(1, events.count { it.at == at("2026-06-02T00:00") })
    }
}

class LateTest {
    @Test fun moreThanFiveMinutesLateIsSilent() {
        val event = Schedule.events(ordinary, placed, at("2026-12-06T12:00"), at("2026-12-06T13:00")).single()
        assertEquals(false, Late.tooLate(event, event.at.plus(Duration.ofMinutes(5))))
        assertTrue(Late.tooLate(event, event.at.plus(Duration.ofMinutes(5).plusSeconds(1))))
    }

    @Test fun theClockListsWhatPassedUnheard() {
        val now = at("2026-12-06T15:30")
        val all = Late.missed(ordinary, placed, at("2026-12-06T09:00"), emptySet(), now)
        assertEquals(listOf(Prayer.DHUHR, Prayer.ASR), all.map { it.prayer })
        val some = Late.missed(ordinary, placed, at("2026-12-06T09:00"), setOf(all.first().id), now)
        assertEquals(listOf(Prayer.ASR), some.map { it.prayer })
        assertTrue(Late.missed(ordinary, placed, now, emptySet(), now).isEmpty())
    }

    @Test fun doNotDisturbIsHonoured() {
        assertEquals(AdhanAction.QUIET, AlertDecision.adhan(doNotDisturb = true, inCall = false))
        assertEquals(AdhanAction.PLAY, AlertDecision.adhan(doNotDisturb = false, inCall = false))
    }
}

class TodayTest {
    @Test fun countsDownToTheNextPrayerAndOrdersTheRows() {
        val view = Today.view(ordinary, placed, at("2026-12-06T14:15"))!!
        // The fixture's Asr is 2:53 pm: at 2:15 pm Dhuhr is current and Asr is next.
        assertEquals(Prayer.ASR, view.next.prayer)
        assertEquals(Prayer.DHUHR, view.current?.prayer)
        assertEquals(view.rows.map { it.at }.sorted(), view.rows.map { it.at })
        assertEquals(5, Today.view(ordinary, placed.copy(showSunrise = false), at("2026-12-06T14:15"))!!.rows.size)
    }

    @Test fun ramadanRowsAndIftar() {
        val view = Today.view(ramadan, placed, at("2027-02-19T03:00"))!!
        assertEquals(12, view.ramadanDay)
        assertEquals(listOf(RowType.SUHOOR, RowType.IMSAK, RowType.PRAYER), view.rows.take(3).map { it.type })
        assertTrue(view.rows.single { it.prayer == Prayer.MAGHRIB }.iftar)
    }

    @Test fun expiredCacheGivesNothing() {
        assertNull(Today.view(ordinary, placed, at("2027-01-06T09:00")))
    }
}

class UpdatesTest {
    private val apps = """{"data_revision":3,"data_version":"7","notice":{"id":"n1","text":"New timetable","url":""},
        "platforms":{"quest":{"latest":"1.10.0","minimum":"1.0.0","store_url":"https://s","message":"Better"},
        "android":{"latest":"9.0","minimum":"9.0"}}}"""

    @Test fun readsTheQuestPartOnly() {
        val info = Updates.parse(apps)!!
        assertEquals("1.10.0", info.latest)
        assertEquals("7", info.dataVersion)
    }

    @Test fun anAnswerWithoutPlatformsIsAFailedCheck() {
        assertNull(Updates.parse("""{"status_valid":0}"""))
        assertNull(Updates.parse("not json"))
    }

    @Test fun versionsCompareAsNumbers() {
        assertTrue(Updates.compare("1.10.0", "1.9.0") > 0)
        assertEquals(0, Updates.compare("1.0", "1.0.0"))
    }

    @Test fun oneBannerInOrder() {
        val info = Updates.parse(apps)!!
        fun pick(memory: UpdateMemory, installed: String = "1.0.0") = Banners.pick(installed, info, memory, false, emptyList(), false, false)
        assertTrue(pick(UpdateMemory(), "0.9") is Banner.UpdateRequired)
        assertTrue(pick(UpdateMemory(seenNotice = "n1", dismissedVersion = "1.10.0"), "0.9") is Banner.UpdateRequired)
        assertTrue(pick(UpdateMemory()) is Banner.NoticeBanner)
        assertTrue(pick(UpdateMemory(seenNotice = "n1")) is Banner.UpdateAvailable)
        assertNull(pick(UpdateMemory(seenNotice = "n1", dismissedVersion = "1.10.0")))
        assertEquals(Banner.Offline, Banners.pick("1.0.0", null, UpdateMemory(), false, emptyList(), false, true))
    }
}

class SettingsTest {
    @Test fun survivesSavingAndBadInput() {
        val s = placed.copy(face = Face.SIMPLE, reminderMinutes = 15, hijriAdjust = -1, showSeconds = false)
            .withMode(Prayer.ISHA, AlertMode.CHIME)
        assertEquals(s, SettingsJson.read(SettingsJson.write(s)))
        assertEquals(Settings(), SettingsJson.read("{oops"))
        assertEquals(Face.ASTROLABE, Settings().face)
    }
}

class QiblaTest {
    @Test fun londonBearingAndDistance() {
        assertEquals(118.99, Qibla.bearing(51.5074, -0.1278), 0.05)
        assertEquals(4794.0, Qibla.distanceToKaabaKm(51.5074, -0.1278), 5.0)
    }

    @Test fun turnsTheShortWay() {
        assertEquals(29.0, Qibla.turn(119.0, 90.0), 1e-9)
        assertEquals(-20.0, Qibla.turn(350.0, 10.0), 1e-9)
    }

    @Test fun aheadWithinFiveAndHoldsToSeven() {
        assertTrue(Qibla.ahead(5.0, false))
        assertEquals(false, Qibla.ahead(6.0, false))
        assertTrue(Qibla.ahead(-6.0, true))
        assertEquals(false, Qibla.ahead(7.5, true))
    }

    @Test fun threeWaysOfSettingTheRoomAgree() {
        // The room's "yaw 40" is where the Qibla really is.
        val qibla = 119.0
        assertEquals(40.0, Qibla.inRoom(40.0, qibla, qibla), 1e-9)
        assertEquals(40.0, Qibla.inRoom(40.0 - 119.0 + 360, 0.0, qibla), 1e-9)
        assertEquals(40.0, Qibla.inRoom(89.0, 168.0, qibla), 1e-9)
        assertEquals(10.0, Qibla.trueHeading(9.0, 1.0), 1e-9)
    }
}

class SunTest {
    @Test fun londonDecemberMorning() {
        val sun = Sun.position(Instant.parse("2026-12-06T11:00:00Z"), 51.5074, -0.1278)
        assertEquals(168.0, sun.azimuth, 1.0)
        assertEquals(15.0, sun.altitude, 1.0)
        assertTrue(sun.usable)
    }

    @Test fun equinoxSunriseIsEastAndNightIsNotUsable() {
        val rise = Sun.position(Instant.parse("2027-03-20T06:30:00Z"), 0.0, 0.0)
        assertEquals(90.0, rise.azimuth, 1.0)
        assertEquals(false, Sun.position(Instant.parse("2026-12-06T23:00:00Z"), 51.5074, -0.1278).usable)
        assertNotNull(rise)
    }
}
