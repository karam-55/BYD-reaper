import pytsk3

img_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.img'
img_info = pytsk3.Img_Info(img_path)
fs_info = pytsk3.FS_Info(img_info)

def list_dir(path):
    items = []
    try:
        d = fs_info.open_dir(path)
        for f in d:
            name = f.info.name.name.decode('utf-8', errors='ignore')
            if name in ('.', '..'):
                continue
            meta = f.info.meta
            items.append((name, meta.type if meta else -1, meta.size if meta else 0))
    except Exception as e:
        print(f'Error listing {path}: {e}')
    return items

# Search under /system for the APK directories
search_dirs = ['/system/app', '/system/priv-app']
for base in search_dirs:
    print(f'\nSearching {base}')
    for name, t, size in list_dir(base):
        if 'air' in name.lower() or 'condition' in name.lower() or 'systemset' in name.lower() or 'carset' in name.lower() or 'cluster' in name.lower():
            print(f'  DIR: {name}')
            for sub, st, sz in list_dir(f'{base}/{name}'):
                if sub.endswith('.apk'):
                    print(f'    APK: {base}/{name}/{sub} ({sz} bytes)')
