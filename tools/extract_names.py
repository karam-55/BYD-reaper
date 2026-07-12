import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content)
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\system_settings_all_names.txt'
with open(out_path, 'w', encoding='utf-8') as out:
    for name, val in strings:
        out.write(name + '\n')
print('Names written to', out_path)
print('Total:', len(strings))
