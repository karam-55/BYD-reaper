import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content)
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\system_settings_strings.txt'
with open(out_path, 'w', encoding='utf-8') as out:
    out.write('Total strings: ' + str(len(strings)) + '\n')
    for name, val in strings:
        out.write(name + ' = ' + val + '\n')
print('Written to', out_path)
