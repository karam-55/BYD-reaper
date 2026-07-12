import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\Cluster_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))

# Manual translations for warning/info strings and key labels
translations = {
    'charge_low_temp': 'تذكير: درجة حرارة بطارية الطاقة منخفضة، الطاقة عالية، كفاءة الشحن منخفضة',
    'charge_smart_temt_ctl': 'تذكير: نظام التحكم الذكي في درجة حرارة بطارية الطاقة يعمل',
    'comfirm_car_door': 'يرجى التأكد من إغلاق الأبواب',
    'discharge_discharge_failed': 'فشل التفريغ',
    'discharge_feature_is_to_closed': 'بطارية الطاقة منخفضة، سيتم قطع التفريغ قريباً',
    'discharge_power_soc_lower': 'بطارية الطاقة منخفضة',
    'discharge_tip_2': 'تذكير: البطارية منخفضة، يرجى تشغيل المركبة',
    'take_seat_belt': 'يرجى ربط حزام الأمان للمقعد الرئيسي',
    'tire_low': 'منخفض',
    'warninginfo_ac_limited': 'التكييف محدود بسبب نظام إدارة الحرارة الذكية لبطارية الدفع',
    'warninginfo_acc_system_is_limited': 'نظام ACC محدود',
    'warninginfo_accelerate_brake_pad_wear': 'الضغط على المسرع والمكابح في نفس الوقت يسبب تآكل وسادات المكابح بشكل أسرع',
    'warninginfo_actms_error': 'خطأ في ACTMS، يرجى التواصل مع ورشة BYD للصيانة.',
    'warninginfo_aeb_system_is_limited': 'نظام AEB محدود',
    'warninginfo_air_conditioning_request': 'تم تشغيل المحرك بناءً على طلب تكييف الهواء',
    'warninginfo_atuo_high_speed_wiping': 'مساحات عالية السرعة',
    'warninginfo_auto_1_wiping': 'مساحات AUTO_1',
    'warninginfo_auto_2_wiping': 'مساحات AUTO_2',
    'warninginfo_auto_3_wiping': 'مساحات AUTO_3',
    'warninginfo_auto_4_wiping': 'مساحات AUTO_4',
    'warninginfo_auto_clean_once': 'تنظيف لمرة واحدة',
    'warninginfo_auto_front_wiper_off': 'إيقاف مساحات الأمامية',
    'warninginfo_auto_intermittent_1_wiping': 'مساحات متقطعة 1',
    'warninginfo_auto_intermittent_2_wiping': 'مساحات متقطعة 2',
    'warninginfo_auto_intermittent_3_wiping': 'مساحات متقطعة 3',
    'warninginfo_auto_intermittent_4_wiping': 'مساحات متقطعة 4',
    'warninginfo_auto_low_speed_wiping': 'مساحات منخفضة السرعة',
    'warninginfo_auto_off': 'تلقائي إيقاف',
    'warninginfo_auto_on': 'تلقائي تشغيل',
    'warninginfo_automatic_parking_not_allowed': 'الركن التلقائي غير مسموح به حتى يتم إغلاق الباب، ربط الحزام، وإضاءة ضوء OK.',
    'warninginfo_battery_cause_ac_limited': 'درجة حرارة بطارية الدفع المنخفضة تسبب تقييد التكييف',
    'warninginfo_battery_cause_power_limited': 'درجة حرارة بطارية الدفع المنخفضة تسبب تقييد الطاقة',
    'warninginfo_brake_wear': 'تآكل المكابح',
    'warninginfo_braking_system_fault': 'افحص نظام المكابح',
    'warninginfo_bsd_system_is_limited': 'نظام BSD محدود',
    'warninginfo_car_light_off': 'إضاءة السيارة إيقاف',
    'warninginfo_charging_cover_is_open': 'أغط غطاء الشاحن',
    'warninginfo_check_abs': 'افحص ABS',
    'warninginfo_check_braking_system': 'افحص نظام المكابح',
    'warninginfo_check_discharging_equipments': 'افحص معدات التفريغ',
    'warninginfo_check_epb_system': 'افحص نظام فرامل الوقوف EPB',
    'warninginfo_check_esp_system': 'افحص نظام ESP',
    'warninginfo_check_external_charging_equipments': 'افحص معدات الشحن الخارجية',
    'warninginfo_check_hdc_system': 'افحص نظام HDC',
    'warninginfo_check_headlamp_system': 'افحص نظام المصابيح الأمامية',
    'warninginfo_check_lvps': 'افحص LVPS',
    'warninginfo_check_mmw_radar': 'افحص رادار MMW',
    'warninginfo_check_moon_roof_system': 'افحص نظام فتحة السقف',
    'warninginfo_check_msr_system': 'افحص نظام MSR',
    'warninginfo_check_multichannel_video_controller': 'افحص وحدة التحكم في الفيديو متعدد القنوات',
    'warninginfo_check_obc_system': 'افحص نظام OBC',
    'warninginfo_check_pcw_system': 'يرجى فحص نظام التحذير من الاصطدام التنبؤي (PCWS)',
    'warninginfo_check_pedestrian_detection_system': 'افحص نظام VRU',
    'warninginfo_check_power_system': 'افحص نظام الطاقة',
    'warninginfo_check_shift_system': 'افحص نظام النقل',
    'warninginfo_check_srs': 'افحص SRS',
    'warninginfo_check_steering_system': 'افحص نظام التوجيه',
    'warninginfo_check_the_power_system': 'افحص نظام الطاقة',
    'warninginfo_check_tpms': 'افحص TPMS',
    'warninginfo_check_vehicle_network': 'افحص شبكة المركبة',
    'warninginfo_clean_once': 'تنظيف لمرة واحدة',
    'warninginfo_compulsive_ev_mode': 'وضع EV إجباري، الطاقة محدودة.',
    'warninginfo_cruise_is_activated_failed': 'فشل تفعيل مثبت السرعة',
    'warninginfo_cruise_is_off': 'مثبت السرعة إيقاف',
    'warninginfo_depress_brake_pedal_shift_to_d': 'اضغط دواسة المكابح وانقل إلى D للقيادة',
    'warninginfo_depress_brake_pedal_to_release_epb': 'اضغط دواسة المكابح لتحرير فرامل الوقوف EPB',
    'app_name': 'اللوحة العدادات',
    'common_cancel': 'إلغاء',
    'common_confirm': 'تأكيد',
    'common_ok': 'موافق',
    'common_close': 'إغلاق',
}

# Also include simple translations for other warninginfo strings if present
for name in list(strings.keys()):
    if name.startswith('warninginfo_') and name not in translations:
        val = strings[name]
        # Very rough fallback: translate common words
        ar = val
        ar = ar.replace('Check ', 'افحص ')
        ar = ar.replace('System', 'النظام')
        ar = ar.replace(' is limited', ' محدود')
        ar = ar.replace(' failed', ' فشل')
        ar = ar.replace(' OFF', ' إيقاف')
        ar = ar.replace(' ON', ' تشغيل')
        ar = ar.replace('error', 'خطأ')
        ar = ar.replace('please contact', 'يرجى التواصل مع')
        ar = ar.replace('maintenance', 'الصيانة')
        if ar != val:
            translations[name] = ar

out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\Cluster_decoded\res\values-ar\strings.xml'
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
