import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = dict(re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content))
key_names = [
    'app_language', 'language_settings', 'language_english', 'language_simplified_chinese', 'language_arabic',
    'app_time', 'app_time_zone', 'app_wifi', 'app_bluetooth', 'app_sound', 'app_display', 'app_security',
    'app_storage', 'app_notification', 'app_all_settings_reset', 'factory_reset', 'all_settings_reset_confirm',
    'all_settings_reset_cancel', 'all_settings_reset_title', 'button_confirm', 'button_cancel', 'ok', 'on', 'off',
    'open', 'close', 'back', 'next', 'done', 'setting', 'common_title_back', 'common_title_close', 'app_name',
    'app_input_method', 'app_hotspot', 'app_sunroof_and_sunshade', 'app_factory_reset', 'display_security',
    'app_details', 'running_processes', 'factory_reset_title', 'factory_reset_confirm', 'factory_reset_cancel'
]
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\system_settings_key_pairs.txt'
with open(out_path, 'w', encoding='utf-8') as out:
    for name in key_names:
        if name in strings:
            out.write(name + ' = ' + strings[name] + '\n')
print('Written to', out_path)
