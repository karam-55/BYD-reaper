path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\cluster_strings.txt'
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\cluster_strings_out.txt'
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
with open(out_path, 'w', encoding='utf-8') as out:
    for line in lines:
        out.write(line)
print('Written to', out_path)
