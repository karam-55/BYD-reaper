package com.byd.arabicvoiceassistant

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.os.Build
import android.os.IBinder
import android.os.PowerManager
import android.util.Log
import androidx.core.app.NotificationCompat
import androidx.localbroadcastmanager.content.LocalBroadcastManager

class VoiceAssistantService : Service() {

    companion object {
        const val CHANNEL_ID = "byd_voice_assistant_channel"
        const val NOTIFICATION_ID = 1
        const val ACTION_MANUAL_WAKE = "com.byd.arabicvoiceassistant.ACTION_MANUAL_WAKE"
        private const val TAG = "VoiceAssistantService"
    }

    private val manualWakeReceiver = object : BroadcastReceiver() {
        override fun onReceive(context: Context?, intent: Intent?) {
            if (intent?.action == ACTION_MANUAL_WAKE) {
                Log.d(TAG, "Manual wake triggered")
                onWakeWordDetected()
            }
        }
    }

    private lateinit var wakeWordDetector: WakeWordDetector
    private lateinit var voiceRecognitionManager: VoiceRecognitionManager
    private lateinit var ttsManager: TtsManager
    private lateinit var carCommandExecutor: CarCommandExecutor
    private var wakeLock: PowerManager.WakeLock? = null

    override fun onCreate() {
        super.onCreate()
        createNotificationChannel()

        LocalBroadcastManager.getInstance(this).registerReceiver(
            manualWakeReceiver, IntentFilter(ACTION_MANUAL_WAKE)
        )

        wakeLock = (getSystemService(POWER_SERVICE) as PowerManager).newWakeLock(
            PowerManager.PARTIAL_WAKE_LOCK,
            "BYDVoiceAssistant::Service"
        )
        wakeLock?.acquire()

        ttsManager = TtsManager(this)
        voiceRecognitionManager = VoiceRecognitionManager(this) { recognizedText ->
            handleVoiceCommand(recognizedText)
        }
        wakeWordDetector = WakeWordDetector(this) {
            onWakeWordDetected()
        }
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val simulationMode = intent?.getBooleanExtra("simulation_mode", false) ?: false
        carCommandExecutor = CarCommandExecutor(this, simulationMode)

        startForeground(NOTIFICATION_ID, buildNotification())
        wakeWordDetector.startListening()
        return START_STICKY
    }

    private fun onWakeWordDetected() {
        ttsManager.speak("نعم")
        voiceRecognitionManager.startListening()
    }

    private fun handleVoiceCommand(text: String) {
        val intent = IntentParser.parse(text)
        val resultMessage = carCommandExecutor.execute(intent)
        ttsManager.speak(resultMessage)
        wakeWordDetector.startListening()
    }

    private fun buildNotification(): Notification {
        val pendingIntent = PendingIntent.getActivity(
            this, 0, Intent(this, MainActivity::class.java),
            PendingIntent.FLAG_IMMUTABLE
        )
        return NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("BYD Arabic Voice Assistant")
            .setContentText("Listening for wake word...")
            .setSmallIcon(android.R.drawable.ic_btn_speak_now)
            .setContentIntent(pendingIntent)
            .build()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "BYD Voice Assistant",
                NotificationManager.IMPORTANCE_LOW
            )
            (getSystemService(NOTIFICATION_SERVICE) as NotificationManager).createNotificationChannel(channel)
        }
    }

    override fun onBind(intent: Intent?): IBinder? = null

    override fun onDestroy() {
        super.onDestroy()
        try {
            LocalBroadcastManager.getInstance(this).unregisterReceiver(manualWakeReceiver)
        } catch (e: IllegalArgumentException) {
            Log.w(TAG, "Receiver not registered")
        }
        wakeWordDetector.stopListening()
        voiceRecognitionManager.destroy()
        ttsManager.destroy()
        wakeLock?.release()
    }
}
