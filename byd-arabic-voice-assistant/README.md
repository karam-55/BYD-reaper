# BYD Arabic Voice Assistant

مساعد صوتي عربي يعمل **بدون إنترنت** على شاشة سيارة BYD (DiLink).

## الهدف
تمكين السائق من التحكم بالسيارة عبر الأوامر الصوتية باللغة العربية، بدون الحاجة لاتصال إنترنت.

## المميزات (Phase 1)
- تفعيل صوتي بكلمة "Hey BYD" (في Phase 1) و "يا بي واي" (في Phase 2).
- التعرف على الأوامر العربية offline باستخدام Vosk.
- تنفيذ أوامر: تكييف، أبواب، نوافذ، مصابيح، فتحة السقف، حالة السيارة.
- رد صوتي بالعربية.
- واجهة عربية RTL بسيطة.
- وضع محاكاة (Simulation Mode) للاختبار على أي جهاز Android بدون سيارة.

## المكونات التقنية
| المكون | التقنية |
|--------|---------|
| Wake Word | openWakeWord (ONNX, no API key) / Porcupine (optional) |
| ASR | Vosk Arabic (MGB2 / Linto) |
| NLU | Keyword + Pattern Matching (Fusha + Shami) |
| TTS | Android TTS fallback + Piper TTS Arabic |
| Vehicle Control | BYD SDK → Broadcasts → Shell fallback |

## الأوامر المدعومة
| الأمر | مثال |
|-------|------|
| تشغيل المكيف | "شغّل المكيف" |
| إيقاف المكيف | "أطفئ التكييف" |
| ضبط الحرارة | "خلي الحرارة 22" |
| ضبط المروحة | "المروحة 3" |
| قفل الأبواب | "اقفل الأبواب" / "سكري الأبواب" |
| فتح الأبواب | "افتح الأبواب" |
| فتح النوافذ | "افتح الشبابيك" / "نزل الشبابيك" |
| إغلاق النوافذ | "اقفل الشبابيك" / "طلع الشبابيك" |
| تشغيل المصابيح | "شغّل الأنوار" |
| إطفاء المصابيح | "طفي المصابيح" |
| فتح السقف | "افتح فتحة السقف" |
| إغلاق السقف | "اقفل فتحة السقف" |
| حالة السيارة | "حالة السيارة" |

## هيكل المشروع
```
byd-arabic-voice-assistant/
├── car-app/           # تطبيق Android للسيارة (Kotlin)
├── docs/              # الوثائق والهندسة المعمارية
├── models/            # نماذج ASR/TTS (تحميل يدوي)
├── tools/             # أدوات اختبار ومساعدة
└── README.md
```

## البناء والتشغيل

### 1. تحميل النماذج
انظر `models/README.md` لتحميل:
- Vosk Arabic ASR model (ضعيفة تحميل ونقل إلى الجهاز)
- Piper Arabic TTS voice (اختياري)

Wake Word model (`wake_word.onnx`) وملفات `melspectrogram.onnx` + `embedding_model.onnx` موجودة مدمجة في التطبيق.

ثم انقل نموذج Vosk إلى الجهاز (من داخل مجلد `models/`):
```bash
adb push models/vosk-ar /sdcard/Android/data/com.byd.arabicvoiceassistant/files/model/
```

### 2. Wake Word (اختياري)
التطبيق يستخدم افتراضيًا **openWakeWord** مع نموذج مخصص مدرج في `assets/openwakeword/` (لا يحتاج Access Key).
إذا أردت استخدام Porcupine بدلاً منه:
1. أنشئ حسابًا في [Picovoice Console](https://console.picovoice.ai/) واحصل على Access Key.
2. ضع المفتاح في `car-app/gradle.properties`:
```properties
porcupineAccessKey=YOUR_ACCESS_KEY_HERE
```
3. إذا لم يُضبط المفتاح، سيعمل التطبيق في وضع التفعيل اليدوي (زر **اختبار الصوت** في الواجهة).

### 3. بناء التطبيق
```bash
cd car-app
./gradlew assembleDebug
```
> ملاحظة: المشروع يستخدم JDK المدمج مع Android Studio (`Program Files/Android/Android Studio/jbr`) لأن Gradle 8.9 لا يدعم Java 25.

### 4. تشغيل الاختبارات
```bash
./gradlew test
```

أو اختبار الـ NLU عبر Python:
```bash
python tools/test_intent_parser.py
```

### 5. التثبيت على Android
```bash
adb install car-app/app/build/outputs/apk/debug/app-debug.apk
```

### 6. وضع المحاكاة
التطبيق يعمل الآن في وضع المحاكاة افتراضيًا (`simulation_mode = true`)، مما يعني أنه يمكن تشغيله على أي جهاز Android للاختبار بدون سيارة BYD.

## حالة المشروع
قيد التطوير - Phase 1 MVP. تم إنشاء APK debug وإضافة تفعيل يدوي للاختبار.
