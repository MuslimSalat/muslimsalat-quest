package com.muslimsalat.quest.store

import com.muslimsalat.quest.Config

/** One optional tip. The label is the price from the store, or the planned price if it did not load. */
data class Tip(val sku: String, val label: String, val available: Boolean)

/** SPEC section 8. Tips unlock nothing. The Meta Platform SDK connection is added in the next step. */
object Tips {
    val enabled: Boolean get() = Config.SUPPORT_ENABLED && Config.META_APP_ID.isNotBlank()
}
