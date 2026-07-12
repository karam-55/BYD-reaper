import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_decoded\res\values-ar\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content)
print('Total:', len(strings))
for name, val in strings[:30]:
    print(name, '=', val.encode('unicode_escape').decode('ascii'))
