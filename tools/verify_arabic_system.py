import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_arabic_decoded\res\values-ar\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content)
print('Arabic strings count:', len(strings))
for name, val in strings[:20]:
    print(name, '=', val.encode('unicode_escape').decode('ascii'))
