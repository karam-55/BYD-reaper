package com.byd.arabicvoiceassistant

import android.content.Context
import org.vosk.Model
import org.vosk.Recognizer
import org.vosk.android.RecognitionListener
import org.vosk.android.SpeechService
import java.io.File
import java.lang.Exception

/**
 * Offline Arabic speech recognition using Vosk.
 */
class VoiceRecognitionManager(
    private val context: Context,
    private val onResult: (String) -> Unit
) {
    private var model: Model? = null
    private var speechService: SpeechService? = null

    init {
        loadModel()
    }

    private fun loadModel() {
        try {
            val modelPath = File(context.getExternalFilesDir(null), "model/vosk-ar").absolutePath
            model = Model(modelPath)
        } catch (e: Exception) {
            android.util.Log.e("VoiceRecognition", "Failed to load Vosk model: ${e.message}")
        }
    }

    fun startListening() {
        if (model == null) {
            onResult("")
            return
        }
        try {
            val recognizer = Recognizer(model, 16000.0f)
            speechService = SpeechService(recognizer, 16000.0f)
            speechService?.startListening(object : RecognitionListener {
                override fun onPartialResult(hypothesis: String?) {}
                override fun onResult(hypothesis: String?) {
                    hypothesis?.let { onResult(extractText(it)) }
                }
                override fun onFinalResult(hypothesis: String?) {}
                override fun onError(exception: Exception?) {
                    android.util.Log.e("VoiceRecognition", "Error: ${exception?.message}")
                    onResult("")
                }
                override fun onTimeout() {
                    onResult("")
                }
            })
        } catch (e: Exception) {
            android.util.Log.e("VoiceRecognition", "Listen failed: ${e.message}")
            onResult("")
        }
    }

    private fun extractText(hypothesis: String): String {
        return try {
            val json = org.json.JSONObject(hypothesis)
            json.optString("text", "")
        } catch (e: Exception) {
            ""
        }
    }

    fun destroy() {
        speechService?.stop()
        speechService?.shutdown()
        model?.close()
    }
}
