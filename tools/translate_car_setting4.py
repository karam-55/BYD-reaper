import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Exact translations for important strings only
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
    'dilink_akramys_settings': 'إعدادات أركاميس',
    'dilink_audio_arkamys_3d_motion': 'أركاميس 3D - حركة',
    'dilink_audio_arkamys_3d_nature': 'أركاميس 3D - طبيعة',
    'dilink_audio_arkamys_3d_off': 'أركاميس 3D - إيقاف',
    'dilink_audio_arkamys_soundstage': 'مسرح الصوت أركاميس',
    'dilink_audio_dirac': 'ديراك الصوت',
    'dilink_audio_dirac_mode': 'وضع ديراك الصوت',
    'dilink_audio_dirac_performance': 'أداء ديراك الصوت',
    'dilink_audio_dirac_performance_clarity': 'وضوح الأداء ديراك',
    'dilink_audio_dirac_performance_dynamic': 'ديناميكي الأداء ديراك',
    'dilink_audio_dirac_performance_off': 'إيقاف أداء ديراك',
    'dilink_audio_diraclive_mode_hifi': 'ديراك لايف - Hi-Fi',
    'dilink_audio_diraclive_mode_livestage': 'ديراك لايف - مسرح مباشر',
    'dilink_audio_diraclive_mode_off': 'ديراك لايف - إيقاف',
    'dilink_audio_equilizer': 'موازن الصوت',
    'dilink_audio_loudness': 'Loudness',
    'dilink_audio_settings': 'إعدادات الصوت',
    'dilink_audio_sound_field_setting': 'إعدادات حقل الصوت',
    'dilink_cancel_appointment': 'إلغاء الموعد',
    'dilink_check': 'فحص',
    'dilink_cloud_control_open': 'فتح التحكم السحابي',
    'dilink_color_change': 'تغيير اللون',
    'dilink_default_input_method': 'طريقة الإدخال الافتراضية',
    'dilink_disable_automatic_start': 'تعطيل التشغيل التلقائي',
    'dilink_display_auto': 'تلقائي',
}

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values-ar\strings.xml'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n')
    f.write('<resources>\n')
    count = 0
    for name in sorted(strings.keys()):
        if name in exact:
            f.write(f'    <string name="{name}">{exact[name]}</string>\n')
            count += 1
    f.write('</resources>\n')

print('Wrote', out_path)
print('Translated strings:', count)
