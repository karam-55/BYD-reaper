package com.byd.arabicvoiceassistant

import android.content.Context
import android.util.Log
import ai.picovoice.porcupine.Porcupine
import ai.picovoice.porcupine.PorcupineException
import ai.picovoice.porcupine.PorcupineManager
import java.io.File

/**
 * Wake word detector using Porcupine.
 *
 * Configuration:
 *  - Place a custom keyword file at <externalFilesDir>/porcupine/wake_word.ppn
 *  - Set PORCUPINE_ACCESS_KEY in gradle.properties (or local.properties)
 *
 * If no access key is configured, the detector falls back to manual activation
 * (wake word is disabled and the service can still be triggered via UI).
 */
class WakeWordDetector(
    private val context: Context,
    private val onWakeWord: () -> Unit
) {

    private var porcupineManager: PorcupineManager? = null
    private var isInitialized = false

    fun startListening() {
        if (!isInitialized) {
            init()
        }
        try {
            porcupineManager?.start()
        } catch (e: PorcupineException) {
            Log.e(TAG, "Failed to start Porcupine: ${e.message}")
        }
    }

    fun stopListening() {
        try {
            porcupineManager?.stop()
        } catch (e: PorcupineException) {
            Log.e(TAG, "Failed to stop Porcupine: ${e.message}")
        }
    }

    private fun init() {
        isInitialized = true
        val accessKey = try {
            BuildConfig.PORCUPINE_ACCESS_KEY
        } catch (e: Throwable) {
            null
        }
        if (accessKey.isNullOrBlank() || accessKey == "YOUR_ACCESS_KEY_HERE") {
            Log.w(TAG, "Porcupine access key not configured. Wake word disabled; use manual trigger.")
            return
        }

        val customKeyword = File(context.getExternalFilesDir(null), "porcupine/wake_word.ppn")
        val builder = PorcupineManager.Builder().setAccessKey(accessKey)
        if (customKeyword.exists()) {
            builder.setKeywordPath(customKeyword.absolutePath)
        } else {
            builder.setKeyword(Porcupine.BuiltInKeyword.PORCUPINE)
        }

        try {
            porcupineManager = builder.build(context) { _ ->
                onWakeWord()
            }
        } catch (e: PorcupineException) {
            Log.e(TAG, "Porcupine init failed: ${e.message}")
        }
    }

    companion object {
        private const val TAG = "WakeWordDetector"
    }
}
