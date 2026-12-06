package com.muslimsalat.quest.core

import java.time.Instant
import kotlin.math.asin
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.sin
import kotlin.math.tan

/** Where the sun stands, from the low-precision solar position formulae (good to a fraction of a degree). */
object Sun {
    /** [azimuth] is clockwise from true north; [altitude] above the horizon; both in degrees. */
    data class Position(val azimuth: Double, val altitude: Double) {
        /** High enough to see over buildings, low enough to face without craning. */
        val usable: Boolean get() = altitude in LOWEST..HIGHEST
    }

    const val LOWEST = 3.0
    const val HIGHEST = 60.0

    fun position(at: Instant, latitude: Double, longitude: Double): Position {
        val rad = Math.PI / 180
        val days = at.toEpochMilli() / 86_400_000.0 + 2440587.5 - 2451545.0
        val g = Qibla.wrap360(357.529 + 0.98560028 * days) * rad
        val q = Qibla.wrap360(280.459 + 0.98564736 * days)
        val l = Qibla.wrap360(q + 1.915 * sin(g) + 0.020 * sin(2 * g)) * rad
        val e = (23.439 - 0.00000036 * days) * rad
        val rightAscension = atan2(cos(e) * sin(l), cos(l)) / rad
        val declination = asin(sin(e) * sin(l))
        val sidereal = Qibla.wrap360(280.46061837 + 360.98564736629 * days)
        val hour = Qibla.turn(sidereal + longitude, rightAscension) * rad
        val lat = latitude * rad
        val altitude = asin((sin(lat) * sin(declination) + cos(lat) * cos(declination) * cos(hour)).coerceIn(-1.0, 1.0))
        // Measured from south, westward; turned to count from north.
        val azimuth = atan2(sin(hour), cos(hour) * sin(lat) - tan(declination) * cos(lat)) / rad + 180
        return Position(Qibla.wrap360(azimuth), altitude / rad)
    }
}
