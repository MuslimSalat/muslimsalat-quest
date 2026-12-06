package com.muslimsalat.quest.core

/** Which adhan recording an alert plays: Fajr has its own, every other prayer the standard one. */
enum class Recording { STANDARD, FAJR }

/** Only the Fajr prayer itself. The Suhoor and Imsak chimes and the reminders are not adhans. */
fun AlarmEvent.recording(): Recording =
    if (kind == EventKind.PRAYER && prayer == Prayer.FAJR) Recording.FAJR else Recording.STANDARD
