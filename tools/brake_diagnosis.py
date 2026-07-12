"""
BYD Brake Diagnosis via ADB
فحص الفرامل عبر ADB للسيارة المتصلة حالياً
"""
import subprocess
import re

def adb_command(cmd):
    """Execute ADB command"""
    result = subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True)
    return result.stdout.strip()

def check_brake_status():
    """Check brake system status via Android system properties"""
    print("="*60)
    print("BYD Brake System Diagnosis")
    print("="*60)

    # Check if device is connected
    devices = subprocess.run(['adb', 'devices'], capture_output=True, text=True).stdout
    if 'device' not in devices:
        print("ERROR: No device connected via ADB!")
        return

    print("Device connected: YES\n")

    # Check BYD system properties for brake info
    print("[1/5] Checking system properties...")
    props_to_check = [
        'byd.auto.brake',
        'byd.auto.abs',
        'byd.auto.brake.pressure',
        'byd.auto.brake.pad',
        'byd.auto.brake.fluid',
        'ro.build.version',
        'ro.product.model'
    ]

    for prop in props_to_check:
        value = adb_command(f'getprop {prop}')
        if value:
            print(f"  {prop}: {value}")

    # Check for brake-related processes
    print("\n[2/5] Checking brake system processes...")
    processes = adb_command('ps -A | grep -i brake')
    if processes:
        print(f"  Found:\n{processes}")
    else:
        print("  No brake-specific processes found")

    # Check dmesg for brake errors
    print("\n[3/5] Checking kernel logs for brake errors...")
    dmesg = adb_command('dmesg | grep -i -E "brake|abs|epb|park" | tail -20')
    if dmesg:
        print(f"  Brake-related logs:\n{dmesg}")
    else:
        print("  No brake errors in kernel logs")

    # Check for fault codes in system service
    print("\n[4/5] Checking for fault codes...")
    try:
        # Try to access BYD auto service
        fault_codes = adb_command('dumpsys activity service byd-auto 2>&1 | grep -i fault')
        if fault_codes:
            print(f"  Fault codes found:\n{fault_codes}")
        else:
            print("  No fault codes in service dump")
    except:
        print("  Could not access BYD auto service")

    # Check logcat for brake-related errors
    print("\n[5/5] Checking logcat for brake errors...")
    logcat = adb_command('logcat -d -s BYD Brake BYD_AUTO ABS EPB 2>&1 | tail -30')
    if logcat:
        print(f"  Brake-related logs:\n{logcat}")
    else:
        print("  No brake errors in logcat")

    print("\n" + "="*60)
    print("Diagnosis Complete")
    print("="*60)

if __name__ == '__main__':
    check_brake_status()
