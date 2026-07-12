import os
import pytsk3

img_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.img'

img_info = pytsk3.Img_Info(img_path)
fs_info = pytsk3.FS_Info(img_info)

print("FS info loaded")
root = fs_info.open_dir('/')
print("Root opened")
def list_dir(path):
    items = []
    try:
        d = fs_info.open_dir(path)
        for f in d:
            name = f.info.name.name.decode('utf-8', errors='ignore')
            meta = f.info.meta
            items.append((name, meta.type if meta else -1, meta.size if meta else 0))
    except Exception as e:
        print(f"  Error listing {path}: {e}")
    return items

def read_file(path, out_path):
    try:
        f = fs_info.open(path)
        data = f.read_random(0, f.info.meta.size)
        with open(out_path, 'wb') as out:
            out.write(data)
        print(f"Wrote {out_path} ({len(data)} bytes)")
        return True
    except Exception as e:
        print(f"Error reading {path}: {e}")
        return False

# Extract libbydauto.so for analysis
out_dir = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\system_jars'
os.makedirs(out_dir, exist_ok=True)

read_file('/system/lib/libbydauto.so', os.path.join(out_dir, 'libbydauto_32.so'))
read_file('/system/lib64/libbydauto.so', os.path.join(out_dir, 'libbydauto_64.so'))
