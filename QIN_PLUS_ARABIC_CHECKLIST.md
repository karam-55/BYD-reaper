# BYD Qin Plus Arabic Localization – Checklist

> سيارة Qin Plus جديدة بتيجي بكرا/بعد بكرا. هالملف checklist للتعريب بأسلوب آمن ومجرب (نفس workflow اللي اشتغل على Song Plus).

## 1. قبل ما توصل السيارة

- [ ] تأكد من وجود firmware file للسيارة: الموديل + السنة + إصدار DiLink.
  - مثال: `Qin_Plus_ota_xxx.zip` أو اسم مشابه.
- [ ] جهّز الأدوات:
  - `apktool` (latest)
  - `uber-apk-signer` أو `apksigner`
  - `7-zip` / WinRAR
  - WSL أو Cygwin لـ `debugfs`/`e2fsck`/`simg2img`/`img2sdat`
  - Python للسكريبتات المساعدة
- [ ] نسخة احتياطية كاملة من firmware الأصلي قبل أي تعديل.

## 2. استخراج Firmware

- [ ] فك ضغط الـ OTA zip.
- [ ] استخراج `system.img` (أو `system.new.dat` + `system.transfer.list`).
- [ ] إذا كانت `system.img` sparse:
  ```bash
  simg2img system.img system.raw.img
  ```
- [ ] حدد APKs اللي لازم تعريب:
  - `CarSetting.apk`
  - `AirConditioning.apk`
  - `Cluster.apk`
  - `SystemSettings.apk`
  - أي BYD app ثاني بيظهر UI بالصيني/الإنجليزي.

## 3. الترجمة

- [ ] لكل APK:
  - `apktool d <apk>`
  - أضف `res/values-ar/strings.xml` (أو عدّل الموجود).
  - `apktool b <folder> -o <apk>.unsigned`
- [ ] توقيع الـ APK:
  - بالنسبة لـ system apps: **لازم** يكون التوقيع مطابق للـ platform key الموجود في firmware.
  - استخرج platform key من `security/` داخل firmware:
    - `platform.x509.pem` + `platform.pk8` (أو `shared`/`media` حسب نوع التطبيق).
  - امضِ بـ platform key:
    ```bash
    apksigner sign --key platform.pk8 --cert platform.x509.pem --out signed.apk unsigned.apk
    ```
  - إذا ما لقيت platform key، التطبيق بيشتغل كـ user app بس بيفقد صلاحيات system (ممكن يسبب مشاكل لـ CarSetting/Cluster).
- [ ] احتفظ بنسخة من كل APK أصلي وموقع.

## 4. تعديل system.img

- [ ] شغّل الـ workflow اللي اشتغل على Song Plus:
  ```bash
  # تحت WSL
  e2fsck -yf system.raw.img
  mkdir -p /mnt/system
  debugfs -w system.raw.img
  # استبدل APKs داخل /system/priv-app/ أو /system/app/
  # شدّد على الصلاحيات والـ SELinux contexts
  e2fsck -yf system.raw.img
  ```
- [ ] تأكد من وجود مساحة كافية داخل الـ partition. إذا امتلأ:
  - امسح ملفات غير ضرورية (مثل لغات صينية نادرة) أو
  - استخدم `resize2fs` + `tune2fs` لتكبير الـ partition إذا كان ممكن.
- [ ] حوّل للـ sparse إذا لزم:
  ```bash
  img2simg system.raw.img system.img
  ```
- [ ] أنشئ `system.new.dat` + `system.transfer.list` باستخدام `img2sdat.py`.
- [ ] اضغط بـ Brotli:
  ```bash
  brotli -q 6 -o system.new.dat.br system.new.dat
  ```
- [ ] أعد تجميع الـ OTA zip مع نفس الـ `META-INF` والـ `update-binary`.

## 5. التثبيت على السيارة

- [ ] انسخ الـ OTA المعدّل على USB (FAT32).
- [ ] من شاشة DiLink:
  - إعدادات → تحديث النظام → تحديث محلي (Local Update) → اختر ملف الـ zip.
- [ ] خلي السيارة شغّالة (ACC أو ON) والبطارية مشحونة.
- [ ] لا تطفئ السيارة أثناء التحديث.
- [ ] بعد إعادة التشغيل، تأكد من:
  - [ ] ظهور اللغة العربية في القوائم.
  - [ ] عدم وجود FC/crash للتطبيقات.
  - [ ] عمل المكيف والعداد والإعدادات.

## 6. Fall-back (إذا فشل الـ OTA)

- [ ] إذا دخل bootloop أو ما اشتغل شي:
  - أعد تثبيت firmware الأصلي عبر نفس قسمة التحديث المحلي.
  - أو استخدم engineering mode / BYD recovery mode.
- [ ] احتفظ دائماً بـ USB فيه firmware أصلي.

## 7. ملاحظات مهمة

- **Model mismatch**: firmware Qin Plus مختلف عن Song Plus. لا تستخدم firmware غير مخصص للسيارة.
- **Signature**: system apps لازم يكون توقيعها مطابق. هذا أهم نقطة.
- **Backup**: قبل كل تعديل، خذ نسخة من system.img الأصلي.
- **RTL**: بعض التطبيقات ممكن تظهر العربي مشكوك إذا ما كان في `values-ar` أو إذا الـ layout مش RTL-aware. تأكد من `android:supportsRtl="true"` في AndroidManifest.

## 8. بعد التعريب

- [ ] تثبيت تطبيق BYD Arabic Voice Assistant (الـ APK اللي بنيناه) على السيارة.
- [ ] نسخ نماذج Vosk/Porcupine إلى المسار الصحيح على الجهاز.
- [ ] اختبار الأوامر الصوتية العربية.

---

**آخر تحديث:** 2026-07-12  
**الحالة:** جاهز لاستقبال السيارة وتطبيق الخطوات.
