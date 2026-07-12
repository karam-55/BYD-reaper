#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Convert raw ext4 system image to Android sparse data image."""

from __future__ import print_function
import sys
import os
import tempfile
import struct
import shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rangelib
import sparse_img

# Minimal blockimgdiff replacement for full new.dat generation
class EmptyImage(object):
    blocksize = 4096
    care_map = rangelib.RangeSet()
    clobbered_blocks = rangelib.RangeSet()
    extended = rangelib.RangeSet()
    total_blocks = 0
    file_map = {}

    def ReadRangeSet(self, ranges):
        return ()

    def TotalSha1(self, include_clobbered_blocks=False):
        return sha1().hexdigest()


def write_transfer_list(out, version, new_blocks, total_blocks):
    """Generate transfer list for full OTA (only 'new' commands)."""
    out.write('%d\n' % version)
    out.write('%d\n' % total_blocks)
    out.write('0\n')  # stash entries needed
    out.write('0\n')  # stash entries generated
    out.write('0\n')  # max stash size
    out.write('new %d,%s\n' % (len(new_blocks), ','.join(str(x) for x in new_blocks)))
    out.write('0\n')  # zero blocks


def raw_to_sparse(raw_img, sparse_img_path):
    """Convert raw ext4 image to sparse image with single raw chunk for care data and fill zeros for rest."""
    blocksize = 4096
    with open(raw_img, 'rb') as f:
        f.seek(0, os.SEEK_END)
        total_size = f.tell()
    total_blocks = (total_size + blocksize - 1) // blocksize
    with open(raw_img, 'rb') as f_in:
        with open(sparse_img_path, 'wb') as f_out:
            # sparse header
            f_out.write(struct.pack('<I4H4I',
                0xED26FF3A,  # magic
                1, 0,        # version
                28,          # file header size
                12,          # chunk header size
                blocksize,
                total_blocks,
                1,           # total chunks
                0))          # checksum
            # raw chunk header
            f_out.write(struct.pack('<2H2I',
                0xCAC1,      # raw
                0,
                total_blocks,
                12 + total_blocks * blocksize))
            # copy data
            written = 0
            f_in.seek(0)
            while True:
                data = f_in.read(1024 * 1024)
                if not data:
                    break
                f_out.write(data)
                written += len(data)
            # pad to block boundary
            rem = written % blocksize
            if rem:
                f_out.write(b'\x00' * (blocksize - rem))


def main(raw_img, outdir='.', prefix='system', version=4):
    if not os.path.isdir(outdir):
        os.makedirs(outdir)

    print('Converting raw image to sparse...')
    sparse_path = os.path.join(outdir, prefix + '.simg')
    raw_to_sparse(raw_img, sparse_path)

    print('Building %s.new.dat and %s.transfer.list...' % (prefix, prefix))
    image = sparse_img.SparseImage(sparse_path)
    prefix_path = os.path.join(outdir, prefix)

    # Write .transfer.list
    new_ranges = []
    for s, e in image.care_map:
        new_ranges.extend([s, e])
    with open(prefix_path + '.transfer.list', 'w') as f:
        write_transfer_list(f, version, new_ranges, image.total_blocks)

    # Write .new.dat (raw copy of care data blocks)
    with open(prefix_path + '.new.dat', 'wb') as f:
        for chunk in image.ReadRangeSet(image.care_map):
            f.write(chunk)

    # Empty .patch.dat
    with open(prefix_path + '.patch.dat', 'wb') as f:
        pass

    # Cleanup sparse temp
    os.remove(sparse_path)

    print('Done: %s.new.dat, %s.transfer.list, %s.patch.dat' % (prefix, prefix, prefix))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('image', help='input raw ext4 image')
    parser.add_argument('-o', '--outdir', default='.')
    parser.add_argument('-p', '--prefix', default='system')
    parser.add_argument('-v', '--version', type=int, default=4)
    args = parser.parse_args()
    main(args.image, args.outdir, args.prefix, args.version)
