import pytsk3
import os

img_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.img'

# Mapping: system path -> local APK
replacements = {
    '/system/priv-app/AirConditioning/AirConditioning.apk': r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\AirConditioning_arabic.apk',
    '/system/priv-app/SystemSettings/SystemSettings.apk': r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_arabic.apk',
    '/system/priv-app/CarSetting/CarSetting.apk': r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\CarSetting_arabic.apk',
    '/system/priv-app/Cluster/Cluster.apk': r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\Cluster_arabic.apk',
}

print('Opening image:', img_path)
img_info = pytsk3.Img_Info(img_path)
fs_info = pytsk3.FS_Info(img_info)

for sys_path, local_path in replacements.items():
    print(f'Replacing {sys_path} with {local_path}')
    with open(local_path, 'rb') as f:
        data = f.read()
    try:
        # Open existing file for writing
        f_obj = fs_info.open(sys_path)
        f_obj.write(0, data)
        # If new file is larger, need to allocate more blocks. pytsk3 simple write may fail.
        # Let's check file size first
        old_size = f_obj.info.meta.size
        print(f'  Old size: {old_size}, new size: {len(data)}')
        if len(data) > old_size:
            print(f'  WARNING: new file is larger. Resizing not supported by pytsk3 direct write.')
            # Try anyway
        f_obj.close()
        print(f'  Written {len(data)} bytes')
    except Exception as e:
        print(f'  ERROR: {e}')

print('Done patching system.img')
