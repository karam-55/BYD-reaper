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

### 2. openWakeWord Wake Word (default)
The app already bundles a custom openWakeWord model in `car-app/app/src/main/assets/openwakeword/`:
- `wake_word.onnx` — custom wake word model
- `melspectrogram.onnx` — audio preprocessing model
- `embedding_model.onnx` — speech embedding model

No API key is required. To train a new wake word, use:
https://openwakeword.com/train

Place the new model under:
```
models/openwakeword/wake_word.onnx
```

Then copy it to `car-app/app/src/main/assets/openwakeword/` and rebuild.

### 3. Porcupine Wake Word (optional)
If you prefer Porcupine, create a custom wake word model from:
https://console.picovoice.ai/

Configure the access key in `car-app/gradle.properties`:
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
Copy the Vosk model to the Android device (run from the `models/` parent folder):
```
adb push models/vosk-ar /sdcard/Android/data/com.byd.arabicvoiceassistant/files/model/
```

The openWakeWord models are already bundled in `assets/`, so they do not need to be pushed separately.
