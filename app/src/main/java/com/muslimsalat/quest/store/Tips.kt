package com.muslimsalat.quest.store

import android.content.Context
import com.muslimsalat.quest.Config
import horizon.core.android.driver.coroutines.HorizonPlatformConfig
import horizon.core.android.driver.coroutines.HorizonServiceConnection
import horizon.platform.iap.Iap
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

/** One optional tip. [price] is the store's own price; null while it did not load (the button then shows disabled). */
data class Tip(val sku: String, val planned: String, val price: String?)

sealed interface TipResult {
    data object Thanks : TipResult
    data object Failed : TipResult
}

/**
 * SPEC section 8: four optional one-time tips through Meta's own in-app purchase. They unlock nothing.
 * Tips need the app's ID from the Meta dashboard and are tested only with Meta test users.
 */
object Tips {
    val enabled: Boolean get() = Config.SUPPORT_ENABLED && Config.META_APP_ID.isNotBlank()

    private var connected = false
    private val iap by lazy { Iap() }

    private fun connect(context: Context, scope: CoroutineScope) {
        if (connected) return
        HorizonServiceConnection.connect(Config.META_APP_ID, context.applicationContext, scope, HorizonPlatformConfig())
        connected = true
    }

    /** Bound by product id, never by position. A tip that did not load keeps its planned label and is disabled. */
    suspend fun load(context: Context, scope: CoroutineScope): List<Tip> {
        if (!enabled) return emptyList()
        val priced = try {
            connect(context, scope)
            val results = iap.getProductsBySku(scope, Config.TIP_PRODUCTS.map { it.first })
            withContext(Dispatchers.IO) { results.fetchInitialPage().get() }
            results.fetchedPages.flatMap { it.contents }.associate { it.sku to it.formattedPrice }
        } catch (_: Exception) {
            emptyMap()
        }
        val tips = Config.TIP_PRODUCTS.map { (sku, planned) -> Tip(sku, planned, priced[sku]) }
        // No product loaded at all: the whole section is hidden.
        return if (tips.all { it.price == null }) emptyList() else tips
    }

    /** Consumes a tip left unconsumed (an unconsumed purchase is refunded after three days). Quiet when anything fails. */
    suspend fun settleOld(context: Context, scope: CoroutineScope) {
        if (!enabled) return
        try {
            connect(context, scope)
            iap.getViewerPurchases().forEach { iap.consumePurchase(it.sku) }
        } catch (_: Exception) {
            // Tried again at the next launch.
        }
    }

    suspend fun give(sku: String): TipResult = try {
        iap.launchCheckoutFlow(sku)
        // Consumed at once, so the same tip can be given again; every transaction is acknowledged.
        iap.consumePurchase(sku)
        TipResult.Thanks
    } catch (_: Exception) {
        TipResult.Failed
    }
}
