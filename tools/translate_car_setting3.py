import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Exact name translations for important strings
exact = {
    'app_name': 'إعدادات السيارة',
    'common_app_name': 'إعدادات السيارة',
    'common_cancel': 'إلغاء',
    'common_close': 'إغلاق',
    'common_confirm_try_again': 'حاول مرة أخرى',
    'common_dialog_cancel': 'إلغاء',
    'common_dialog_confirm': 'تأكيد',
    'common_ok': 'موافق',
    'common_understand': 'فهمت',
    'dialog_cancel': 'إلغاء',
    'dialog_confirm': 'تأكيد',
    'app_menu_title_vehicle_settings': 'إعدادات المركبة',
    'app_menu_title_vehicle_health': 'صحة المركبة',
    'app_menu_title_dilink': 'DiLink',
    'app_menu_title_dipilot': 'DiPilot',
    'app_menu_title_energy': 'الطاقة',
    'app_menu_title_new_energy': 'الطاقة الجديدة',
    'app_unit': 'الوحدة',
    'dilink_application': 'التطبيق',
    'dilink_auto_time': 'الوقت التلقائي',
    'dilink_auxiliary_function': 'وظيفة مساعدة',
    'dilink_cancel_appointment': 'إلغاء الموعد',
    'dilink_check': 'فحص',
    'dilink_cloud_control_open': 'فتح التحكم السحابي',
    'dilink_color_change': 'تغيير اللون',
    'dilink_default_input_method': 'طريقة الإدخال الافتراضية',
    'dilink_disable_automatic_start': 'تعطيل التشغيل التلقائي',
    'dilink_display_auto': 'تلقائي',
    'dilink_display_boot_warning_hint': 'تحذير التشغيل',
    'dilink_display_brightness_adjustment_percent': 'نسبة ضبط السطوع',
    'dilink_display_close_screen': 'إغلاق الشاشة',
    'dilink_display_deep_color': 'لون داكن',
    'dilink_display_light_color': 'لون فاتح',
    'dilink_display_meter_navigation': 'التنقل في العداد',
    'dilink_display_multimedia_brightness_adjustment': 'ضبط سطوع الوسائط',
    'dilink_display_multimedia_screensaver': 'حافظة شاشة الوسائط',
}

# Substring rules: longer/more specific first
rules = [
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
    ('cloud_control_open', 'فتح التحكم السحابي'),
    ('cancel_appointment', 'إلغاء الموعد'),
    ('default_input_method', 'طريقة الإدخال الافتراضية'),
    ('disable_automatic_start', 'تعطيل التشغيل التلقائي'),
    ('audio_settings', 'إعدادات الصوت'),
    ('sound_field_setting', 'إعدادات حقل الصوت'),
    ('sound_field', 'حقل الصوت'),
    ('arkamys_3d_motion', 'أركاميس 3D - حركة'),
    ('arkamys_3d_nature', 'أركاميس 3D - طبيعة'),
    ('arkamys_3d_off', 'أركاميس 3D - إيقاف'),
    ('arkamys_soundstage', 'مسرح الصوت أركاميس'),
    ('dirac_performance_clarity', 'وضوح الأداء ديراك'),
    ('dirac_performance_dynamic', 'ديناميكي الأداء ديراك'),
    ('dirac_performance_off', 'إيقاف أداء ديراك'),
    ('diraclive_mode_hifi', 'ديراك لايف - Hi-Fi'),
    ('diraclive_mode_livestage', 'ديراك لايف - مسرح مباشر'),
    ('diraclive_mode_off', 'ديراك لايف - إيقاف'),
    ('audio_dirac', 'ديراك الصوت'),
    ('audio_dirac_mode', 'وضع ديراك الصوت'),
    ('audio_dirac_performance', 'أداء ديراك الصوت'),
    ('audio_diraclive', 'ديراك لايف الصوت'),
    ('audio_equilizer', 'موازن الصوت'),
    ('audio_loudness', 'ال loudness'),
    ('audio_settings', 'إعدادات الصوت'),
    ('audio_sound_field', 'حقل الصوت'),
    ('seekbar_name', 'شريط التمرير'),
    ('akramys_settings', 'إعدادات أركاميس'),
    ('dirac', 'ديراك'),
    ('arkamys', 'أركاميس'),
    ('akramys', 'أركاميس'),
    ('equalizer', 'موازن الصوت'),
    ('equilizer', 'موازن الصوت'),
    ('loudness', 'ال loudness'),
    ('soundstage', 'مسرح الصوت'),
    ('clarity', 'الوضوح'),
    ('dynamic', 'ديناميكي'),
    ('hifi', 'Hi-Fi'),
    ('livestage', 'المسرح المباشر'),
    ('motion', 'الحركة'),
    ('nature', 'الطبيعة'),
    ('confirm_try_again', 'حاول مرة أخرى'),
    ('dialog_cancel', 'إلغاء'),
    ('dialog_confirm', 'تأكيد'),
    ('common_cancel', 'إلغاء'),
    ('common_close', 'إغلاق'),
    ('common_confirm', 'تأكيد'),
    ('common_ok', 'موافق'),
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
    ('meter', 'العداد'),
    ('screen', 'الشاشة'),
    ('unit', 'الوحدة'),
    ('level', 'المستوى'),
    ('font_style', 'نمط الخط'),
    ('font', 'الخط'),
    ('off', 'إيقاف'),
    ('on', 'تشغيل'),
]

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values-ar\strings.xml'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')
    f.write('<resources>\n')
    count = 0
    for name in sorted(strings.keys()):
        translated = None
        if name in exact:
            translated = exact[name]
        else:
            for key, val in rules:
                if key in name:
                    translated = val
                    break
        if translated:
            f.write(f'    <string name="{name}">{translated}</string>\n')
            count += 1
    f.write('</resources>\n')

print('Wrote', out_path)
print('Translated strings:', count)
