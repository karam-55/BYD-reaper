import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Key car settings translations
translations = {
    'app_name': 'إعدادات السيارة',
    'car_setting': 'إعدادات السيارة',
    'vehicle_settings': 'إعدادات المركبة',
    'air_conditioning': 'التكييف',
    'ac_settings': 'إعدادات التكييف',
    'seat_settings': 'إعدادات المقاعد',
    'door_settings': 'إعدادات الأبواب',
    'window_settings': 'إعدادات النوافذ',
    'mirror_settings': 'إعدادات المرايا',
    'light_settings': 'إعدادات الإضاءة',
    'driving_settings': 'إعدادات القيادة',
    'safety_settings': 'إعدادات الأمان',
    'comfort_settings': 'إعدادات الراحة',
    'reset': 'إعادة تعيين',
    'confirm': 'تأكيد',
    'cancel': 'إلغاء',
    'ok': 'موافق',
    'on': 'تشغيل',
    'off': 'إيقاف',
    'open': 'فتح',
    'close': 'إغلاق',
    'back': 'رجوع',
    'next': 'التالي',
    'done': 'تم',
    'save': 'حفظ',
    'apply': 'تطبيق',
    'warning': 'تحذير',
    'tips': 'تلميحات',
    'language': 'اللغة',
    'theme': 'السمة',
    'time': 'الوقت',
    'date': 'التاريخ',
    'volume': 'الصوت',
    'brightness': 'السطوع',
    'display': 'الشاشة',
    'sound': 'الصوت',
    'bluetooth': 'Bluetooth',
    'wifi': 'Wi-Fi',
    'hotspot': 'نقطة اتصال',
    'usb': 'USB',
    'system_update': 'تحديث النظام',
    'about': 'حول',
    'version': 'الإصدار',
}

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values-ar\strings.xml'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')
    f.write('<resources>\n')
    count = 0
    for name in sorted(strings.keys()):
        if name in translations:
            f.write(f'    <string name="{name}">{translations[name]}</string>\n')
            count += 1
    f.write('</resources>\n')

print('Wrote', out_path)
print('Translated strings:', count)
