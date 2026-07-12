package com.byd.arabicvoiceassistant

import android.content.Context
import android.speech.tts.TextToSpeech
import java.util.Locale

/**
 * Text-to-Speech manager.
 * Phase 1 uses Android built-in TTS as fallback until Piper TTS is integrated.
 */
class TtsManager(context: Context) {

    private var tts: TextToSpeech? = null
    private var isReady = false

    init {
        tts = TextToSpeech(context) { status ->
            if (status == TextToSpeech.SUCCESS) {
                tts?.language = Locale("ar")
                isReady = true
            }
        }
    }

    fun speak(text: String) {
        if (isReady) {
            tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, null)
        } else {
            android.util.Log.w("TtsManager", "TTS not ready yet")
        }
    }

    fun destroy() {
        tts?.stop()
        tts?.shutdown()
    }
}
