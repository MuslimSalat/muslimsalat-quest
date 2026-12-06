package com.muslimsalat.quest.core

/** At most one banner shows on the clock, the highest of these. */
sealed interface Banner {
    data class UpdateRequired(val message: String) : Banner
    data object AlarmPermission : Banner
    data class Missed(val events: List<AlarmEvent>) : Banner
    data class NoticeBanner(val notice: Notice) : Banner
    data class UpdateAvailable(val version: String, val message: String) : Banner
    data object NotificationsOff : Banner
    data object Offline : Banner
}

object Banners {
    fun pick(
        installed: String,
        info: AppsInfo?,
        memory: UpdateMemory,
        alarmDenied: Boolean,
        missed: List<AlarmEvent>,
        notificationsOff: Boolean,
        offline: Boolean,
    ): Banner? = when {
        Updates.belowMinimum(installed, info) -> Banner.UpdateRequired(info!!.message)
        alarmDenied -> Banner.AlarmPermission
        missed.isNotEmpty() -> Banner.Missed(missed)
        info?.notice != null && info.notice.id != memory.seenNotice -> Banner.NoticeBanner(info.notice)
        Updates.newer(installed, info) && info!!.latest != memory.dismissedVersion -> Banner.UpdateAvailable(info.latest, info.message)
        notificationsOff && !memory.notificationsDismissed -> Banner.NotificationsOff
        offline -> Banner.Offline
        else -> null
    }
}
