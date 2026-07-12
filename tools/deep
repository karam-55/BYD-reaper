"""
BYD Deep Diagnosis - Brake System & Fault Codes
تشخيص عميق للفرامل وأكواد الأعطال
"""
import subprocess
import json

def adb(cmd):
    return subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True).stdout.strip()

def check_vehicle_info():
    """Get vehicle information"""
    print("="*60)
    print("VEHICLE INFORMATION")
    print("="*60)

    model = adb('getprop ro.product.model')
    build = adb('getprop ro.build.version.release')
    byd_version = adb('getprop ro.build.display.id')

    print(f"Model: {model}")
    print(f"Android: {build}")
    print(f"BYD Build: {byd_version}")

def check_byd_services():
    """Check BYD auto services"""
    print("\n" + "="*60)
    print("BYD SYSTEM SERVICES")
    print("="*60)

    services = adb('service list | grep -i byd')
    if services:
        print(f"BYD Services:\n{services}")
    else:
        print("No BYD services listed (might need root)")

    # Try dumpsys
    dump = adb('dumpsys activity services | grep -i byd | head -20')
    if dump:
        print(f"\nActive BYD services:\n{dump}")

def check_brake_sensors():
    """Check brake sensor data via CAN bus info"""
    print("\n" + "="*60)
    print("BRAKE SENSOR DATA")
    print("="*60)

    # Check for CAN bus interfaces
    can_info = adb('ls -la /dev/ | grep -i can')
    if can_info:
        print(f"CAN interfaces:\n{can_info}")
    else:
        print("No CAN interfaces in /dev/")

    # Check for sensor nodes
    sensors = adb('ls -la /sys/class/ | grep -i sensor')
    if sensors:
        print(f"\nSensor nodes:\n{sensors}")

    # Check brake-specific files
    brake_files = adb('find /system -name "*brake*" -o -name "*abs*" -o -name "*epb*" 2>/dev/null | head -10')
    if brake_files:
        print(f"\nBrake-related files:\n{brake_files}")

def check_dtc_codes():
    """Check Diagnostic Trouble Codes"""
    print("\n" + "="*60)
    print("DIAGNOSTIC TROUBLE CODES (DTC)")
    print("="*60)

    # Try to read from BYD service
    dtc = adb('dumpsys byd-auto 2>&1 | grep -i -E "dtc|fault|error|warn" | head -20')
    if dtc:
        print(f"DTC info:\n{dtc}")
    else:
        print("No DTC via dumpsys")

    # Check for fault code files
    fault_files = adb('find /data -name "*fault*" -o -name "*dtc*" 2>/dev/null | head -10')
    if fault_files:
        print(f"\nFault code files:\n{fault_files}")

def check_hardware_info():
    """Check hardware components"""
    print("\n" + "="*60)
    print("HARDWARE COMPONENTS")
    print("="*60)

    # CPU info
    cpu = adb('cat /proc/cpuinfo | head -10')
    print(f"CPU:\n{cpu}")

    # Memory
    mem = adb('cat /proc/meminfo | head -5')
    print(f"\nMemory:\n{mem}")

def check_battery_status():
    """Check battery status (for reference)"""
    print("\n" + "="*60)
    print("BATTERY STATUS")
    print("="*60)

    battery = adb('dumpsys battery')
    if battery:
        print(battery)

def main():
    print("="*60)
    print("BYD DEEP DIAGNOSIS - Brake System & Vehicle Health")
    print("="*60)
    print()

    check_vehicle_info()
    check_byd_services()
    check_brake_sensors()
    check_dtc_codes()
    check_hardware_info()
    check_battery_status()

    print("\n" + "="*60)
    print("DIAGNOSIS COMPLETE")
    print("="*60)
    print("\nIf you see fault codes or errors, copy them here for analysis.")
    print("If no errors shown, the brake system might be hardware issue.")

if __name__ == '__main__':
    main()
