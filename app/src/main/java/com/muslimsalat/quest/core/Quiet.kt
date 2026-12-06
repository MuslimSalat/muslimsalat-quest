package com.muslimsalat.quest.core

/** What to do when a prayer set to "Adhan" falls due. */
enum class AdhanAction {
    PLAY,

    /** Do Not Disturb is honoured: a silent notice that says why. */
    QUIET,
}

object AlertDecision {
    fun adhan(doNotDisturb: Boolean, inCall: Boolean) = if (doNotDisturb || inCall) AdhanAction.QUIET else AdhanAction.PLAY
}
