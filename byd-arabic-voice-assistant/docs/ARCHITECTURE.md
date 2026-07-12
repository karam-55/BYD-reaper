# BYD Arabic Voice Assistant - Architecture

## Overview
An offline Arabic voice assistant that runs directly on the BYD DiLink head unit.

```
┌─────────────────────────────────────────┐
│             User speaks Arabic          │
└─────────────────┬───────────────────────┘
                  ▼
┌─────────────────────────────────────────┐
│     Wake Word Detection (Porcupine)     │
│          "يا بي واي"                   │
└─────────────────┬───────────────────────┘
                  ▼
┌─────────────────────────────────────────┐
│   Speech Recognition (Vosk Arabic)      │
│         Text output                     │
└─────────────────┬───────────────────────┘
                  ▼
┌─────────────────────────────────────────┐
│      Intent Parser (Keyword/Regex)     │
│    Map Arabic text → action + params    │
└─────────────────┬───────────────────────┘
                  ▼
┌─────────────────────────────────────────┐
│   Vehicle Command Executor (BYD API)    │
│    Broadcasts / service calls / shell    │
└─────────────────┬───────────────────────┘
                  ▼
┌─────────────────────────────────────────┐
│   Text-to-Speech (Piper / Android TTS)  │
│         Arabic voice response             │
└─────────────────────────────────────────┘
```

## Modules

### 1. `VoiceAssistantService`
Foreground service running continuously. Coordinates wake word, ASR, and command execution.

### 2. `WakeWordDetector`
Listens for the trigger phrase. When detected, starts voice recognition.

### 3. `VoiceRecognitionManager`
Runs Vosk model on microphone audio. Returns Arabic text.

### 4. `IntentParser`
Maps natural Arabic commands to structured intents:
- `AC_ON`, `AC_OFF`, `AC_TEMP`
- `DOORS_LOCK`, `DOORS_UNLOCK`
- `WINDOWS_OPEN`, `WINDOWS_CLOSE`
- `LIGHTS_ON`, `LIGHTS_OFF`
- `SUNROOF_OPEN`, `SUNROOF_CLOSE`
- `GET_STATUS`

### 5. `CarCommandExecutor`
Sends commands to the vehicle using:
- Android broadcasts
- Shell `am broadcast` commands (requires high privileges)

### 6. `TtsManager`
Speaks the response in Arabic.

## Data Flow
1. Service starts and loads ASR model.
2. Wake word detector runs continuously.
3. On wake word: VAD/ASR records and transcribes command.
4. Intent is parsed.
5. Vehicle action is executed.
6. TTS replies with confirmation.
7. System returns to wake word listening.

## Model Assets
Models are stored in:
```
Android/data/com.byd.arabicvoiceassistant/files/model/
├── vosk-ar/           # Vosk Arabic model
├── porcupine/         # Wake word model
└── piper-ar/          # Piper TTS voice
```

## Security Notes
- The app does NOT handle steering, braking, or throttle.
- Door/window commands should ideally require the vehicle to be stopped or in Park.
- Requires system-level permissions or installation as a system app.
