path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\car_strings.txt'
out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\car_short_strings.txt'
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
with open(out_path, 'w', encoding='utf-8') as out:
    for line in lines:
        line = line.strip()
        if '=' in line:
            name, val = line.split('=', 1)
            if len(val.strip()) < 40:
                out.write(line + '\n')
print('Done')
