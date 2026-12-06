package com.muslimsalat.quest

import android.app.Application
import android.content.Context
import com.muslimsalat.quest.alarm.AlarmScheduler
import com.muslimsalat.quest.alarm.Channels
import com.muslimsalat.quest.alarm.RefreshWorker
import com.muslimsalat.quest.data.Repository
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

val Context.app: App get() = applicationContext as App

class App : Application() {
    val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
    lateinit var repo: Repository
    lateinit var scheduler: AlarmScheduler

    override fun onCreate() {
        super.onCreate()
        Channels.create(this)
        scheduler = AlarmScheduler(this)
        repo = Repository(this, scope, onChange = ::changed)
        RefreshWorker.daily(this)
        scope.launch { com.muslimsalat.quest.store.Tips.settleOld(this@App, scope) }
    }

    /** Brings the alarms in line with the saved state. */
    fun changed() {
        scheduler.reschedule(repo.current)
    }
}
