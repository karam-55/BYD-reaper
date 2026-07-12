path = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\car_short_strings.txt'
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()
for line in lines[:100]:
    if '=' in line:
        print(line.split('=', 1)[0].strip())
