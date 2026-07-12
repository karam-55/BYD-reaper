import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\Cluster_decoded\res\values\strings.xml'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
strings = re.findall(r'<string[^>]*name="([^"]+)"[^>]*>([^<]*)</string>', content)
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\cluster_strings.txt'
with open(out_path, 'w', encoding='utf-8') as out:
    for name, val in strings:
        out.write(name + ' = ' + val + '\n')
print('Total:', len(strings))
print('Written to', out_path)
