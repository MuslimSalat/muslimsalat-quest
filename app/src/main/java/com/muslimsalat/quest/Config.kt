package com.muslimsalat.quest

object Config {
    /** This app's own key, so the server counts it apart (SPEC section 2). It identifies the app; it is no secret. */
    const val API_KEY = "ms_quest_dd47383ca0a6a711d61ed54976524feb"
    const val API_BASE = BuildConfig.API_BASE
    const val APPS_URL = BuildConfig.APPS_URL
    const val PLATFORM = "quest"

    const val WEBSITE = "https://muslimsalat.com/"

    /** In-app purchase tips (SPEC section 8). They unlock nothing. */
    const val SUPPORT_ENABLED = BuildConfig.SUPPORT_ENABLED
    const val META_APP_ID = BuildConfig.QUEST_APP_ID
    val TIP_PRODUCTS = listOf("tip3" to "$2.99", "tip10" to "$9.99", "tip25" to "$24.99", "tip50" to "$49.99")
        .map { (suffix, label) -> "com.muslimsalat.quest.$suffix" to label }

    val ADHAN = R.raw.adhan

    /** The slot for a Fajr recording with "as-salatu khayrun min an-nawm"; until one is supplied, the same adhan. */
    val ADHAN_FAJR = R.raw.adhan

    /** adhan.mp3 begins with almost nine seconds of silence and ends in silence. */
    const val ADHAN_START_MS = 8_800L
    const val ADHAN_END_MS = 211_800L
}
