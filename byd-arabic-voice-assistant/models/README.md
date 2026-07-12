# Models

This folder is a placeholder for the offline AI models used by the voice assistant.

## Required Models

### 1. Vosk Arabic ASR
Download from: https://alphacephei.com/vosk/models

Recommended models for Arabic:
- **Vosk model ar MGB2** (generic Arabic, best for Phase 1):
  - URL: https://alphacephei.com/vosk/models/vosk-model-ar-mgb2-0.4.zip
  - Size: ~318 MB
  - Extract to: `models/vosk-ar/`
- **Vosk model ar Linto** (lighter generic Arabic):
  - URL: https://alphacephei.com/vosk/models/vosk-model-ar-0.22-linto-1.1.0.zip
  - Size: ~1 GB (large)
  - Extract to: `models/vosk-ar/`

Note: Vosk does NOT currently provide a small Arabic model. The smallest Arabic model is Tunisian (~158 MB) which is not suitable for Levantine/Shami use.

Place the extracted folder under:
```
models/vosk-ar/
```

The final path should look like:
```
models/vosk-ar/am/final.mdl
models/vosk-ar/graph/Gr.fst
models/vosk-ar/ivector/
...
```

### 2. Porcupine Wake Word
Create a custom wake word model from:
https://console.picovoice.ai/

Wake word suggestion for Phase 1:
- "Hey BYD" (English, easiest to train)

For Phase 2, train Arabic wake word using openWakeWord or Picovine if Arabic becomes supported.

Place it under:
```
models/porcupine/
```

Example:
```
models/porcupine/wake_word.ppn
```

Then configure the access key in `car-app/gradle.properties`:
```properties
porcupineAccessKey=YOUR_ACCESS_KEY_HERE
```

If the key is not set, the app falls back to a manual trigger button.

### 3. Piper Arabic TTS (optional for Phase 1)
Download Arabic voice models from:
https://huggingface.co/rhasspy/piper-voices/tree/main/ar

Place it under:
```
models/piper-ar/
```

Example:
```
models/piper-ar/ar-speak.onnx
models/piper-ar/ar-speak.onnx.json
```

## Deployment
Copy the model folders to the Android device (run from the `models/` parent folder):
```
adb push models/vosk-ar /sdcard/Android/data/com.byd.arabicvoiceassistant/files/model/
adb push models/porcupine/wake_word.ppn /sdcard/Android/data/com.byd.arabicvoiceassistant/files/porcupine/
```

Or bundle inside `assets/` and extract on first run (will increase APK size).
