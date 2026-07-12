"""
BYD Diagnostic Service - Fault Code Reader
قراءة fault codes من خدمة diagnosticsrv
"""
import subprocess

def adb(cmd):
    return subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True).stdout.strip()

def access_diagnostic_service():
    """Access BYD diagnostic service"""
    print("="*60)
    print("BYD DIAGNOSTIC SERVICE ACCESS")
    print("="*60)

    # Try to dump diagnostic service
    print("\n[1/4] Dumping diagnostic service...")
    diag = adb('dumpsys diagnosticsrv')
    if diag:
        print(f"Diagnostic service info:\n{diag}")

    # Try to read acquisition service
    print("\n[2/4] Dumping acquisition service...")
    acq = adb('dumpsys acquisitionsrv')
    if acq:
        print(f"Acquisition service info:\n{acq}")

    # Try GB Acq Service
    print("\n[3/4] Dumping GB acquisition service...")
    gb = adb('dumpsys gbacqservice')
    if gb:
        print(f"GB Acquisition service info:\n{gb}")

    # Try auto service
    print("\n[4/4] Dumping auto service...")
    auto = adb('dumpsys autoservice')
    if auto:
        print(f"Auto service info:\n{auto}")

def check_brake_faults():
    """Check brake-specific faults"""
    print("\n" + "="*60)
    print("BRAKE FAULT CODES")
    print("="*60)

    # Check for brake/abs/epb in logs
    print("\nSearching for brake-related logs...")
    brake_logs = adb('logcat -d | grep -i -E "brake|abs|epb|park|emergency" | tail -50')
    if brake_logs:
        print(f"Brake logs:\n{brake_logs}")
    else:
        print("No brake logs found")

    # Check system logs
    print("\nChecking system logs for errors...")
    sys_logs = adb('logcat -d *:E | tail -30')
    if sys_logs:
        print(f"System errors:\n{sys_logs}")

def check_can_bus():
    """Check CAN bus communication"""
    print("\n" + "="*60)
    print("CAN BUS STATUS")
    print("="*60)

    # Check for CAN-related processes
    can_proc = adb('ps -A | grep -i can')
    if can_proc:
        print(f"CAN processes:\n{can_proc}")
    else:
        print("No CAN processes found")

    # Check for serial interfaces
    serial = adb('ls -la /dev/tty* 2>/dev/null')
    if serial:
        print(f"\nSerial interfaces:\n{serial}")

def main():
    print("="*60)
    print("BYD ADVANCED DIAGNOSIS - Fault Codes & Brake System")
    print("="*60)
    print()

    access_diagnostic_service()
    check_brake_faults()
    check_can_bus()

    print("\n" + "="*60)
    print("DIAGNOSIS COMPLETE")
    print("="*60)
    print("\nIMPORTANT:")
    print("If you replaced brakes from another car, check:")
    print("1. Brake pad sensors (if equipped)")
    print("2. ABS sensor compatibility")
    print("3. Electronic Parking Brake (EPB) calibration")
    print("4. Brake fluid level sensor")
    print("\nHardware mismatch can cause system to detect 'wrong parts'")

if __name__ == '__main__':
    main()
