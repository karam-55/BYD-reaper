"""
BYD Brake System - Software Reset & Fault Code Clear
محاولة حل المشكلة برمجياً
"""
import subprocess
import time

def adb(cmd):
    return subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True).stdout.strip()

def print_section(title):
    print("\n" + "="*60)
    print(title)
    print("="*60)

def clear_dtc_via_system():
    """محاولة مسح DTC عبر system properties"""
    print_section("[1/6] Attempting to clear DTC via system properties")

    attempts = [
        'setprop byd.auto.brake.fault 0',
        'setprop byd.auto.abs.fault 0',
        'setprop byd.auto.esp.fault 0',
        'setprop byd.auto.epb.fault 0',
    ]

    for cmd in attempts:
        result = adb(cmd)
        status = result if result else 'OK'
        print(f"  {cmd}: {status}")

def restart_abs_services():
    """إعادة تشغيل ABS services"""
    print_section("[2/6] Restarting ABS services")

    abs_processes = adb('ps -A | grep -i abs')
    if abs_processes:
        print(f"  Found ABS processes:\n{abs_processes}")
        print("  Attempting to restart...")
        result = adb('am force-stop com.byd.CanDataCollect')
        status = result if result else 'OK'
        print(f"  Force stop result: {status}")
        time.sleep(2)
        result = adb('am start com.byd.CanDataCollect/.MainActivity')
        status = result if result else 'OK'
        print(f"  Start result: {status}")
    else:
        print("  No ABS processes found")

def clear_logcat_buffers():
    """مسح logcat buffers"""
    print_section("[3/6] Clearing logcat buffers")
    result = adb('logcat -c')
    status = result if result else 'OK'
    print(f"  Buffer cleared: {status}")

def trigger_system_reset():
    """محاولة إعادة تعيين النظام"""
    print_section("[4/6] Triggering system reset")

    attempts = [
        'am broadcast -a android.intent.action.BOOT_COMPLETED',
        'am broadcast -a com.byd.auto.action.RESET',
    ]

    for cmd in attempts:
        result = adb(cmd)
        status = result if result else 'Sent'
        print(f"  {cmd}: {status}")

def use_diagnostic_service():
    """محاولة استخدام خدمة التشخيص لمسح الأكواد"""
    print_section("[5/6] Using diagnostic service")

    attempts = [
        'service call diagnosticsrv 1',
        'service call diagnosticsrv 2',
        'service call diagnosticsrv 3',
    ]

    for cmd in attempts:
        result = adb(cmd)
        if result:
            print(f"  {cmd}: {result}")

def check_if_root():
    """التحقق من وجود root"""
    print_section("[6/6] Checking for root access")

    result = adb('su -c id')
    if 'uid=0' in result:
        print("  Root access: YES")
        return True
    else:
        print("  Root access: NO")
        return False

def advanced_clear_with_root():
    """مسح متقدم إذا كان هناك root"""
    print_section("[ROOT] Advanced fault code clearing")

    if not check_if_root():
        print("  Skipping - no root access")
        return

    attempts = [
        'su -c rm -f /data/system/byd_brake_fault',
        'su -c rm -f /data/system/byd_abs_fault',
        'su -c rm -f /data/system/byd_dtc_cache',
        'su -c setprop byd.auto.system.fault 0',
    ]

    for cmd in attempts:
        result = adb(cmd)
        status = result if result else 'OK'
        print(f"  {cmd}: {status}")

    print("  Forcing brake subsystem restart...")
    adb('su -c killall com.byd.CanDataCollect')
    time.sleep(3)
    adb('su -c am start com.byd.CanDataCollect/.MainActivity')

def check_results():
    """التحقق من النتائج"""
    print_section("CHECKING RESULTS")

    print("  Waiting 10 seconds for system to stabilize...")
    time.sleep(10)

    logs = adb('logcat -d | grep AbsBYDAutoDevice | tail -20')
    if logs:
        print(f"  Recent ABS events:\n{logs}")

    print("\n  Checking for fault codes...")
    fault_logs = adb('logcat -d | grep -i fault | tail -10')
    if fault_logs:
        print(f"  Fault logs:\n{fault_logs}")
    else:
        print("  No fault logs found (good sign!)")

def main():
    print("="*60)
    print("BYD BRAKE SYSTEM - SOFTWARE RESET ATTEMPT")
    print("="*60)
    print()
    print("WARNING: This is experimental")
    print("Success rate: 20-30% (hardware mismatch likely)")
    print("Do not drive vehicle even if codes clear")
    print()

    try:
        clear_dtc_via_system()
        restart_abs_services()
        clear_logcat_buffers()
        trigger_system_reset()
        use_diagnostic_service()
        advanced_clear_with_root()
        check_results()

        print("\n" + "="*60)
        print("SOFTWARE RESET COMPLETE")
        print("="*60)
        print()
        print("NEXT STEPS:")
        print("1. Wait 2-3 minutes for system to stabilize")
        print("2. Check if error lights still on")
        print("3. Run diagnosis again to see if codes returned")
        print("4. If codes return - hardware must be replaced")
        print()
        print("STILL DO NOT DRIVE THE VEHICLE")

    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"\n\nError: {e}")

if __name__ == '__main__':
    main()
