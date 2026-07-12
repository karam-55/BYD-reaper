import os
import zipfile

src_dir = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted'
out_zip = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\UpdateFull.zip'

exclude = {'system.img'}

with zipfile.ZipFile(out_zip, 'w', zipfile.ZIP_DEFLATED, allowZip64=True) as zf:
    for root, dirs, files in os.walk(src_dir):
        for file in files:
            if file in exclude:
                print(f'Skipping {file}')
                continue
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, src_dir)
            print(f'Adding {arcname}')
            zf.write(file_path, arcname)

print(f'Created {out_zip}')
print(f'Size: {os.path.getsize(out_zip) / (1024*1024):.2f} MB')
