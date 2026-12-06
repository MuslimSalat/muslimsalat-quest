package com.muslimsalat.quest.ui

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import com.muslimsalat.quest.alarm.AdhanService
import com.muslimsalat.quest.app
import kotlinx.coroutines.launch

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        stopIfAsked(intent)
        setContent { AppRoot() }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        stopIfAsked(intent)
    }

    /** Opening the app from the adhan's notification stops it. */
    private fun stopIfAsked(intent: Intent?) {
        if (intent?.getBooleanExtra(EXTRA_STOP, false) == true) AdhanService.stopNow(this)
    }

    override fun onResume() {
        super.onResume()
        // The clock was closed or asleep: look again for new times, updates and notices.
        app.scope.launch {
            app.repo.checkApps()
            app.repo.refresh()
            app.changed()
        }
    }

    companion object {
        const val EXTRA_STOP = "ms.stop"
    }
}
