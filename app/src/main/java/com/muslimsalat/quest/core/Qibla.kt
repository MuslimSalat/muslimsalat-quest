package com.muslimsalat.quest.core

import kotlin.math.asin
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.pow
import kotlin.math.sin
import kotlin.math.sqrt

object Qibla {
    const val KAABA_LAT = 21.4225
    const val KAABA_LNG = 39.8262
    private const val EARTH_KM = 6371.0

    /** A traveller who has moved this far gets the times of the new place (its own mosque). */
    const val MOVE_KM = 5.0

    /** "Qibla ahead" comes on within this many degrees ... */
    const val AHEAD = 5.0

    /** ... and goes off again only past this many, so it does not flicker at the edge. */
    const val LOST = 7.0

    fun distanceKm(lat1: Double, lng1: Double, lat2: Double, lng2: Double): Double {
        val p1 = Math.toRadians(lat1)
        val p2 = Math.toRadians(lat2)
        val h = sin((p2 - p1) / 2).pow(2) + cos(p1) * cos(p2) * sin(Math.toRadians(lng2 - lng1) / 2).pow(2)
        return 2 * EARTH_KM * asin(sqrt(h))
    }

    fun distanceToKaabaKm(lat: Double, lng: Double) = distanceKm(lat, lng, KAABA_LAT, KAABA_LNG)

    /** Degrees clockwise from true north. */
    fun bearing(lat: Double, lng: Double): Double {
        val p1 = Math.toRadians(lat)
        val p2 = Math.toRadians(KAABA_LAT)
        val dl = Math.toRadians(KAABA_LNG - lng)
        return wrap360(Math.toDegrees(atan2(sin(dl) * cos(p2), cos(p1) * sin(p2) - sin(p1) * cos(p2) * cos(dl))))
    }

    fun wrap360(degrees: Double): Double = ((degrees % 360) + 360) % 360

    /** How far to turn, -180..180; positive is to the right. */
    fun turn(qibla: Double, heading: Double): Double {
        val d = wrap360(qibla - heading)
        return if (d > 180) d - 360 else d
    }

    fun ahead(turn: Double, wasAhead: Boolean) = kotlin.math.abs(turn) <= if (wasAhead) LOST else AHEAD

    /**
     * A headset has no compass. The wearer faces something whose true bearing is known ([knownBearing]:
     * the Qibla itself, the sun or north) while the head points along [headYaw] in the room
     * (degrees, clockwise seen from above). The answer is the Qibla's direction in the room.
     */
    fun inRoom(headYaw: Double, knownBearing: Double, qibla: Double) = wrap360(headYaw + turn(qibla, knownBearing))

    /** A magnetic compass heading made into a true one (declination is positive to the east). */
    fun trueHeading(magnetic: Double, declination: Double) = wrap360(magnetic + declination)

    fun moved(oldLat: Double?, oldLng: Double?, lat: Double, lng: Double): Boolean =
        oldLat == null || oldLng == null || distanceKm(oldLat, oldLng, lat, lng) > MOVE_KM
}
