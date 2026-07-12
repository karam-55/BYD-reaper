#!/bin/sh
set -e

BASE="/mnt/host/c/Users/FIX 11/Desktop/BYD reaper"
IMG="$BASE/firmware_extracted/update_extracted/system.img"
WORK="$BASE/tools/byd_patch_tmp"
mkdir -p "$WORK"

# Copy APKs into work dir to avoid path issues with spaces
cp "$BASE/firmware_extracted/AirConditioning_arabic.apk" "$WORK/AirConditioning.apk"
cp "$BASE/firmware_extracted/SystemSettings_arabic.apk" "$WORK/SystemSettings.apk"
cp "$BASE/firmware_extracted/CarSetting_arabic.apk" "$WORK/CarSetting.apk"
cp "$BASE/firmware_extracted/Cluster_arabic.apk" "$WORK/Cluster.apk"

# Check filesystem
/usr/sbin/e2fsck -f -n "$IMG" || true

# Use debugfs to replace files. Write command expects the file already exists and fits in allocated blocks.
/usr/sbin/debugfs -w "$IMG" <<EOF
rm /system/priv-app/AirConditioning/AirConditioning.apk
rm /system/priv-app/SystemSettings/SystemSettings.apk
rm /system/priv-app/CarSetting/CarSetting.apk
rm /system/priv-app/Cluster/Cluster.apk
write "$WORK/AirConditioning.apk" /system/priv-app/AirConditioning/AirConditioning.apk
write "$WORK/SystemSettings.apk" /system/priv-app/SystemSettings/SystemSettings.apk
write "$WORK/CarSetting.apk" /system/priv-app/CarSetting/CarSetting.apk
write "$WORK/Cluster.apk" /system/priv-app/Cluster/Cluster.apk
EOF

# Check filesystem again
/usr/sbin/e2fsck -f -y "$IMG" || true

echo "Patched system.img"
