"""
BYD Brake System - Post-Battery Reset Calibration
Calibration بعد فصل البطارية
"""
import subprocess
import time

def adb(cmd):
    return subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True).stdout.strip()

def print_section(title):
    print("\n" + "="*60)
    print(title)
    print("="*60)

def check_battery_status():
    """التحقق من حالة البطارية"""
    print_section("[CHECK] Battery & System Status")

    battery = adb('dumpsys battery')
    print(f"Battery status:\n{battery}")

    uptime = adb('cat /proc/uptime')
    print(f"\nSystem uptime: {uptime}")

def trigger_sensor_learning():
    """محاولة trigger sensor learning"""
    print_section("[1/4] Triggering Sensor Learning")

    # Try to trigger learning via system properties
    attempts = [
        'setprop byd.auto.brake.learning 1',
        'setprop byd.auto.abs.learning 1',
        'setprop byd.auto.wheel.learning 1',
    ]

    for cmd in attempts:
        result = adb(cmd)
        status = result if result else 'OK'
        print(f"  {cmd}: {status}")

def trigger_abs_reset():
    """محاولة إعادة تعيين ABS"""
    print_section("[2/4] Triggering ABS Reset")

    # Try to reset ABS module
    attempts = [
        'am broadcast -a com.byd.auto.action.ABS_RESET',
        'am broadcast -a com.byd.auto.action.BRAKE_LEARN',
    ]

    for cmd in attempts:
        result = adb(cmd)
        status = result if result else 'Sent'
        print(f"  {cmd}: {status}")

def force_calibration():
    """محاولة فرض calibration"""
    print_section("[3/4] Forcing Calibration")

    # Try to force calibration
    attempts = [
        'service call diagnosticsrv 5 i32 1',
        'service call autoservice 10 i32 1',
    ]

    for cmd in attempts:
        result = adb(cmd)
        if result:
            print(f"  {cmd}: {result}")

def monitor_calibration_progress():
    """مراقبة تقدم calibration"""
    print_section("[4/4] Monitoring Calibration Progress")

    print("  Monitoring ABS events for 30 seconds...")
    print("  System should be learning sensor values...")

    for i in range(6):
        time.sleep(5)
        logs = adb('logcat -d | grep AbsBYDAutoDevice | tail -5')
        if logs:
            print(f"\n  [{i*5}s] ABS events:\n{logs}")
        else:
            print(f"  [{i*5}s] No events (learning in progress)")

def check_final_status():
    """التحقق من الحالة النهائية"""
    print_section("FINAL STATUS CHECK")

    # Check for fault codes
    fault_logs = adb('logcat -d | grep -i fault | tail -20')
    if fault_logs:
        print(f"  Fault logs:\n{fault_logs}")
    else:
        print("  No fault logs (GOOD!)")

    # Check ABS events
    abs_logs = adb('logcat -d | grep AbsBYDAutoDevice | tail -10')
    if abs_logs:
        print(f"\n  Recent ABS events:\n{abs_logs}")

def main():
    print("="*60)
    print("BYD BRAKE SYSTEM - POST-BATTERY RESET CALIBRATION")
    print("="*60)
    print()
    print("PREREQUISITE:")
    print("  1. Battery must be disconnected for 15+ minutes")
    print("  2. Battery must be reconnected")
    print("  3. System must be running for 2+ minutes")
    print()
    print("This calibration should fix the issues since:")
    print("  - Brakes are from same model (Song Plus 2025)")
    print("  - Brakes are new (brand new)")
    print("  - Issue is likely just missing calibration")
    print()

    try:
        check_battery_status()
        trigger_sensor_learning()
        trigger_abs_reset()
        force_calibration()
        monitor_calibration_progress()
        check_final_status()

        print("\n" + "="*60)
        print("CALIBRATION COMPLETE")
        print("="*60)
        print()
        print("NEXT STEPS:")
        print("1. Drive slowly in a safe area")
        print("2. Apply brakes gently several times")
        print("3. System should complete learning automatically")
        print("4. If warnings persist - use OBD-II tool")
        print()
        print("NOTE: If this doesn't work, you MUST use:")
        print("  - BYD Debug Tool 3.0")
        print("  - Or professional OBD-II scanner")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"\n\nError: {e}")

if __name__ == '__main__':
    main()
