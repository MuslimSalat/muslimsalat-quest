package com.muslimsalat.quest.alarm

import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.net.Uri
import android.os.Bundle
import android.os.SystemClock
import androidx.core.app.ServiceCompat
import androidx.media3.common.AudioAttributes
import androidx.media3.common.C
import androidx.media3.common.MediaItem
import androidx.media3.common.MediaMetadata
import androidx.media3.common.PlaybackException
import androidx.media3.common.Player
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.session.CommandButton
import androidx.media3.session.DefaultMediaNotificationProvider
import androidx.media3.session.MediaSession
import androidx.media3.session.MediaSessionService
import androidx.media3.session.SessionCommand
import androidx.media3.session.SessionResult
import com.google.common.util.concurrent.Futures
import com.google.common.util.concurrent.ListenableFuture
import com.muslimsalat.quest.Config
import com.muslimsalat.quest.R
import com.muslimsalat.quest.app
import com.muslimsalat.quest.core.AlarmEvent
import com.muslimsalat.quest.core.Prayer
import com.muslimsalat.quest.core.recording
import com.muslimsalat.quest.ui.MainActivity
import com.muslimsalat.quest.ui.Words
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

data class Playing(val event: AlarmEvent, val startedAt: Long, val durationMs: Long, val chime: Boolean) {
    fun elapsed(now: Long = SystemClock.elapsedRealtime()) = (now - startedAt).coerceIn(0, durationMs)
}

/** What the screens watch to show the Stop bar and fill the astrolabe's band. */
object AdhanState {
    internal val playing = MutableStateFlow<Playing?>(null)
    val now: StateFlow<Playing?> = playing.asStateFlow()
}

/**
 * Plays the whole adhan with the app closed, through a Media3 session so that Horizon's system media
 * controls show it with Stop. It ends on Stop, on a tap in the app, or when another app takes the audio.
 */
class AdhanService : MediaSessionService() {
    private lateinit var player: ExoPlayer
    private var session: MediaSession? = null
    private var current: AlarmEvent? = null
    private var preview = false

    override fun onCreate() {
        super.onCreate()
        player = ExoPlayer.Builder(this)
            .setAudioAttributes(AudioAttributes.Builder().setUsage(C.USAGE_MEDIA).setContentType(C.AUDIO_CONTENT_TYPE_MUSIC).build(), true)
            .setWakeMode(C.WAKE_MODE_LOCAL)
            .build()
        player.addListener(object : Player.Listener {
            override fun onPlaybackStateChanged(state: Int) {
                if (state == Player.STATE_ENDED) end(finished = true)
            }

            override fun onPlayWhenReadyChanged(playWhenReady: Boolean, reason: Int) {
                // Paused from the system controls, or by another app taking the audio: the adhan is over.
                if (!playWhenReady && AdhanState.now.value != null) end(finished = false)
            }

            override fun onPlayerError(error: PlaybackException) = end(finished = false)
        })
        val stop = CommandButton.Builder(CommandButton.ICON_STOP)
            .setDisplayName(getString(R.string.stop))
            .setSessionCommand(SessionCommand(STOP_COMMAND, Bundle.EMPTY))
            .build()
        session = MediaSession.Builder(this, player)
            .setSessionActivity(Notifier(this).open())
            .setCallback(object : MediaSession.Callback {
                override fun onConnect(session: MediaSession, controller: MediaSession.ControllerInfo): MediaSession.ConnectionResult =
                    MediaSession.ConnectionResult.AcceptedResultBuilder(session)
                        .setAvailableSessionCommands(MediaSession.ConnectionResult.DEFAULT_SESSION_COMMANDS.buildUpon().add(SessionCommand(STOP_COMMAND, Bundle.EMPTY)).build())
                        .build()

                override fun onCustomCommand(session: MediaSession, controller: MediaSession.ControllerInfo, customCommand: SessionCommand, args: Bundle): ListenableFuture<SessionResult> {
                    if (customCommand.customAction == STOP_COMMAND) end(finished = false)
                    return Futures.immediateFuture(SessionResult(SessionResult.RESULT_SUCCESS))
                }
            })
            .build()
        session?.setMediaButtonPreferences(listOf(stop))
        setMediaNotificationProvider(
            DefaultMediaNotificationProvider.Builder(this)
                .setChannelId(Channels.ADHAN).setNotificationId(Notifier.PLAYING_ID).build().apply { setSmallIcon(R.drawable.ic_notification) },
        )
    }

    override fun onGetSession(controllerInfo: MediaSession.ControllerInfo): MediaSession? = session

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        super.onStartCommand(intent, flags, startId)
        val event = intent?.takeIf { it.action == PLAY }?.event()
        if (event == null) {
            end(finished = false)
            return START_NOT_STICKY
        }
        val state = app.repo.current
        // The five-second rule: a notification at once; Media3 then takes over the same id.
        try {
            ServiceCompat.startForeground(this, Notifier.PLAYING_ID, Notifier(this).playing(state, event), ServiceInfo.FOREGROUND_SERVICE_TYPE_MEDIA_PLAYBACK)
        } catch (_: IllegalStateException) {
            stopSelf()
            return START_NOT_STICKY
        }
        Notifier(this).cancel(Notifier.id(event))
        Notifier(this).cancel(Notifier.SUHOOR_ID)
        current = event
        preview = intent.getBooleanExtra(PREVIEW, false)
        val chime = intent.getBooleanExtra(CHIME, false)
        val title = Words.name(this, event)
        val item = if (chime) {
            MediaItem.Builder().setUri(Uri.parse("android.resource://$packageName/${R.raw.chime}"))
        } else {
            // The standard recording starts with almost nine seconds of silence and ends in silence.
            val clip = Config.clip(event.recording())
            val clipping = MediaItem.ClippingConfiguration.Builder().setStartPositionMs(clip.startMs)
            clip.endMs?.let { clipping.setEndPositionMs(it) }
            MediaItem.Builder().setUri(Uri.parse("android.resource://$packageName/${clip.res}"))
                .setClippingConfiguration(clipping.build())
        }.setMediaMetadata(MediaMetadata.Builder().setTitle(title).setArtist(state.data?.meta?.city).build()).build()
        player.volume = state.settings.adhanVolume
        player.setMediaItem(item)
        player.prepare()
        val length = if (chime) 4_000L else Config.clip(event.recording()).let { (it.endMs ?: durationOf(it.res)) - it.startMs }
        AdhanState.playing.value = Playing(event, SystemClock.elapsedRealtime(), length, chime)
        player.play()
        return START_NOT_STICKY
    }

    /** The length of a recording in res/raw, for the progress bar. */
    private fun durationOf(res: Int): Long = runCatching {
        android.media.MediaMetadataRetriever().use { r ->
            resources.openRawResourceFd(res).use { fd -> r.setDataSource(fd.fileDescriptor, fd.startOffset, fd.length) }
            r.extractMetadata(android.media.MediaMetadataRetriever.METADATA_KEY_DURATION)!!.toLong()
        }
    }.getOrDefault(180_000L)

    private fun end(finished: Boolean) {
        val event = current
        val chime = AdhanState.now.value?.chime == true
        AdhanState.playing.value = null
        current = null
        player.stop()
        player.clearMediaItems()
        ServiceCompat.stopForeground(this, ServiceCompat.STOP_FOREGROUND_REMOVE)
        if (finished && event != null && !preview && !chime) Notifier(this).played(app.repo.current, event)
        stopSelf()
    }

    override fun onDestroy() {
        AdhanState.playing.value = null
        session?.release()
        session = null
        player.release()
        super.onDestroy()
    }

    companion object {
        private const val PLAY = "com.muslimsalat.quest.PLAY"
        private const val STOP = "com.muslimsalat.quest.STOP"
        private const val STOP_COMMAND = "stop"
        private const val PREVIEW = "ms.preview"
        private const val CHIME = "ms.chime"

        /** [preview]: the user pressed "Play the adhan" or "Play now", so it is neither alert nor record. */
        fun play(context: Context, event: AlarmEvent, preview: Boolean, chime: Boolean = false): Intent =
            Intent(context, AdhanService::class.java).setAction(PLAY)
                .setData(Uri.parse("ms://play/${event.id}/$preview/$chime")).putEvent(event)
                .putExtra(PREVIEW, preview).putExtra(CHIME, chime)

        fun stop(context: Context): Intent = Intent(context, AdhanService::class.java).setAction(STOP)

        /** Safe to call at any time, including when nothing plays. */
        fun stopNow(context: Context) {
            if (AdhanState.now.value != null) context.startService(stop(context))
        }
    }
}
