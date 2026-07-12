package com.byd.arabicvoiceassistant

import android.content.Context
import android.util.Log
import com.rementia.openwakeword.lib.WakeWordEngine
import com.rementia.openwakeword.lib.model.DetectionMode
import com.rementia.openwakeword.lib.model.WakeWordModel
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.launch

/**
 * Wake word detector using openWakeWord + ONNX Runtime.
 *
 * The model is bundled in assets/openwakeword/wake_word.onnx.
 * No API key or company email is required.
 */
class WakeWordDetector(
    private val context: Context,
    private val onWakeWord: () -> Unit
) {

    private var engine: WakeWordEngine? = null
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

    fun startListening() {
        if (engine != null) {
            Log.d(TAG, "Wake word engine already running")
            return
        }
        try {
            val models = listOf(
                WakeWordModel(
                    name = "wake_word",
                    modelPath = "openwakeword/wake_word.onnx",
                    threshold = 0.5f
                )
            )
            engine = WakeWordEngine(
                context = context,
                models = models,
                detectionMode = DetectionMode.SINGLE_BEST
            )
            engine?.start()
            scope.launch {
                engine?.detections?.collect { detection ->
                    Log.d(TAG, "Detection: ${detection.model.name} score=${detection.score}")
                    if (detection.score >= detection.model.threshold) {
                        onWakeWord()
                    }
                }
            }
            Log.i(TAG, "openWakeWord engine started")
        } catch (e: Exception) {
            Log.e(TAG, "Failed to start openWakeWord: ${e.message}", e)
        }
    }

    fun stopListening() {
        try {
            engine?.stop()
        } catch (e: Exception) {
            Log.e(TAG, "Error stopping engine: ${e.message}")
        }
        engine = null
        scope.cancel()
    }

    companion object {
        private const val TAG = "WakeWordDetector"
    }
}
