import re
import xml.etree.ElementTree as ET

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Manual translations for key strings
translations = {
    'app_language': 'اللغة',
    'language_settings': 'إعدادات اللغة',
    'language_english': 'English',
    'language_simplified_chinese': 'الصينية المبسطة',
    'language_arabic': 'العربية',
    'app_time': 'الوقت',
    'app_time_zone': 'المنطقة الزمنية',
    'app_wifi': 'Wi-Fi',
    'app_bluetooth': 'Bluetooth',
    'app_sound': 'الصوت',
    'app_display': 'الشاشة',
    'app_security': 'الأمان',
    'app_storage': 'التخزين',
    'app_notification': 'الإشعارات',
    'app_all_settings_reset': 'إعادة تعيين جميع الإعدادات',
    'factory_reset': 'إعادة ضبط المصنع',
    'all_settings_reset_confirm': 'إعادة التعيين',
    'all_settings_reset_cancel': 'إلغاء',
    'all_settings_reset_title': 'إعادة تعيين جميع الإعدادات',
    'button_confirm': 'موافق',
    'button_cancel': 'إلغاء',
    'ok': 'موافق',
    'on': 'تشغيل',
    'off': 'إيقاف',
    'open': 'فتح',
    'close': 'إغلاق',
    'back': 'رجوع',
    'next': 'التالي',
    'done': 'تم',
    'setting': 'الإعدادات',
    'common_title_back': 'رجوع',
    'common_title_close': 'إغلاق',
    'app_name': 'إعدادات النظام',
    'app_input_method': 'طريقة الإدخال',
    'app_hotspot': 'نقطة اتصال',
    'app_sunroof_and_sunshade': 'فتحة السقف والستارة',
    'app_factory_reset': 'إعادة ضبط المصنع',
    'display_security': 'أمان العرض',
    'app_details': 'تفاصيل التطبيق',
    'running_processes': 'العمليات الجارية',
    'factory_reset_title': 'إعادة ضبط المصنع',
    'factory_reset_confirm': 'إعادة الضبط',
    'factory_reset_cancel': 'إلغاء',
}

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\res\values-ar\strings.xml'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')
    f.write('<resources>\n')
    for name in sorted(translations.keys()):
        if name in strings:
            val = translations[name]
            f.write(f'    <string name="{name}">{val}</string>\n')
    f.write('</resources>\n')

print('Wrote', out_path)
print('Translated strings:', len([n for n in translations if n in strings]))
