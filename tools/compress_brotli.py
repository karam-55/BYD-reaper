import os
import sys
import brotli

def compress_file(in_path, out_path, quality=11, lgwin=24, mode=brotli.MODE_GENERIC):
    print(f'Compressing {in_path} -> {out_path}')
    with open(in_path, 'rb') as f_in:
        data = f_in.read()
    compressed = brotli.compress(data, quality=quality, lgwin=lgwin, mode=mode)
    with open(out_path, 'wb') as f_out:
        f_out.write(compressed)
    print(f'Original: {len(data)} bytes, Compressed: {len(compressed)} bytes')

if __name__ == '__main__':
    in_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.new.dat'
    out_path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\update_extracted\system.new.dat.br'
    compress_file(in_path, out_path)
