import pytsk3

img_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.img'
img_info = pytsk3.Img_Info(img_path)
fs_info = pytsk3.FS_Info(img_info)

paths = [
    '/system/priv-app/AirConditioning/AirConditioning.apk',
    '/system/priv-app/SystemSettings/SystemSettings.apk',
    '/system/priv-app/CarSetting/CarSetting.apk',
    '/system/priv-app/Cluster/Cluster.apk',
]

expected = {
    '/system/priv-app/AirConditioning/AirConditioning.apk': 19871354,
    '/system/priv-app/SystemSettings/SystemSettings.apk': 6185441,
    '/system/priv-app/CarSetting/CarSetting.apk': 87964751,
    '/system/priv-app/Cluster/Cluster.apk': 20707008,
}

for p in paths:
    f = fs_info.open(p)
    size = f.info.meta.size
    status = 'OK' if size == expected[p] else 'MISMATCH'
    print(f'{status}: {p} => {size} bytes (expected {expected[p]})')
