import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Translation rules: name substring -> Arabic translation
# More specific rules first
rules = [
    ('app_name', 'إعدادات السيارة'),
    ('common_app_name', 'إعدادات السيارة'),
    ('menu_title_vehicle_settings', 'إعدادات المركبة'),
    ('vehicle_settings', 'إعدادات المركبة'),
    ('menu_title_vehicle_health', 'صحة المركبة'),
    ('menu_title_dilink', 'DiLink'),
    ('menu_title_dipilot', 'DiPilot'),
    ('menu_title_energy', 'الطاقة'),
    ('menu_title_new_energy', 'الطاقة الجديدة'),
    ('audio_settings', 'إعدادات الصوت'),
    ('display_settings', 'إعدادات العرض'),
    ('brightness_adjustment', 'ضبط السطوع'),
    ('multimedia_brightness', 'سطوع الوسائط'),
    ('display_brightness', 'سطوع الشاشة'),
    ('close_screen', 'إغلاق الشاشة'),
    ('boot_warning', 'تحذير التشغيل'),
    ('clock_one', 'الساعة ١'),
    ('clock_two', 'الساعة ٢'),
    ('clock_three', 'الساعة ٣'),
    ('deep_color', 'لون داكن'),
    ('light_color', 'لون فاتح'),
    ('body_color', 'لون الهيكل'),
    ('meter_navigation', 'التنقل في العداد'),
    ('screensaver', 'حافظة الشاشة'),
    ('auto_time', 'الوقت التلقائي'),
    ('auxiliary_function', 'وظيفة مساعدة'),
    ('color_change', 'تغيير اللون'),
    ('default_input_method', 'طريقة الإدخال الافتراضية'),
    ('cloud_control_open', 'فتح التحكم السحابي'),
    ('cancel_appointment', 'إلغاء الموعد'),
    ('check', 'فحص'),
    ('disable_automatic_start', 'تعطيل التشغيل التلقائي'),
    ('akramys', 'أركاميس'),
    ('arkamys', 'أركاميس'),
    ('dirac', 'ديراك'),
    ('diraclive', 'ديراك لايف'),
    ('equalizer', 'موازن الصوت'),
    ('equilizer', 'موازن الصوت'),
    ('loudness', 'ال loudness'),
    ('sound_field', 'حقل الصوت'),
    ('soundstage', 'مسرح الصوت'),
    ('clarity', 'الوضوح'),
    ('dynamic', 'ديناميكي'),
    ('hifi', 'Hi-Fi'),
    ('livestage', 'المسرح المباشر'),
    ('motion', 'الحركة'),
    ('nature', 'الطبيعة'),
    ('off', 'إيقاف'),
    ('on', 'تشغيل'),
    ('cancel', 'إلغاء'),
    ('confirm', 'تأكيد'),
    ('ok', 'موافق'),
    ('close', 'إغلاق'),
    ('open', 'فتح'),
    ('back', 'رجوع'),
    ('done', 'تم'),
    ('save', 'حفظ'),
    ('apply', 'تطبيق'),
    ('warning', 'تحذير'),
    ('reset', 'إعادة تعيين'),
    ('settings', 'الإعدادات'),
    ('setting', 'الإعداد'),
    ('language', 'اللغة'),
    ('theme', 'السمة'),
    ('time', 'الوقت'),
    ('date', 'التاريخ'),
    ('volume', 'الصوت'),
    ('brightness', 'السطوع'),
    ('display', 'العرض'),
    ('sound', 'الصوت'),
    ('bluetooth', 'Bluetooth'),
    ('wifi', 'Wi-Fi'),
    ('hotspot', 'نقطة اتصال'),
    ('usb', 'USB'),
    ('system_update', 'تحديث النظام'),
    ('about', 'حول'),
    ('version', 'الإصدار'),
    ('vehicle', 'المركبة'),
    ('energy', 'الطاقة'),
    ('audio', 'الصوت'),
    ('display', 'العرض'),
    ('meter', 'العداد'),
    ('screen', 'الشاشة'),
    ('unit', 'الوحدة'),
    ('level', 'المستوى'),
    ('font_style', 'نمط الخط'),
    ('font', 'الخط'),
    ('common_', ''),  # skip generic common_ labels if no specific rule matched
]

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values-ar\strings.xml'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')
    f.write('<resources>\n')
    count = 0
    for name in sorted(strings.keys()):
        translated = None
        for key, val in rules:
            if key in name:
                translated = val
                break
        if translated:
            # Skip generic placeholders
            if translated == '' and 'common_' in name:
                continue
            f.write(f'    <string name="{name}">{translated}</string>\n')
            count += 1
    f.write('</resources>\n')

print('Wrote', out_path)
print('Translated strings:', count)
