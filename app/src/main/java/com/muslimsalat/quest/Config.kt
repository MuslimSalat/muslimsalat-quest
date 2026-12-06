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

    /** A recording in res/raw and the part of it that is played. [endMs] null: to the end. */
    class Clip(val res: Int, val startMs: Long, val endMs: Long?)

    /** adhan.mp3 begins with almost nine seconds of silence and ends in silence. */
    private val STANDARD = Clip(R.raw.adhan, 8_800L, 211_800L)

    /** Fajr's own recording, with "as-salatu khayrun min an-nawm" (SPEC section 3); already trimmed. */
    private val FAJR = Clip(R.raw.adhan_fajr, 0L, null)

    fun clip(recording: com.muslimsalat.quest.core.Recording): Clip =
        if (recording == com.muslimsalat.quest.core.Recording.FAJR) FAJR else STANDARD
}
