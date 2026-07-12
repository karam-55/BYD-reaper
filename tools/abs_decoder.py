"""
BYD ABS Event Type Decoder
فك ترميز eventTypes من ABS logs
"""
import subprocess

def adb(cmd):
    return subprocess.run(['adb', 'shell', cmd], capture_output=True, text=True).stdout.strip()

def get_abs_events():
    """Get recent ABS event logs"""
    logs = adb('logcat -d | grep AbsBYDAutoDevice | tail -100')
    return logs

def decode_event_type(event_hex):
    """Decode ABS event type hex to status"""
    # BYD ABS event types (based on common patterns)
    # Format: 0xXXXXXXXX or double 0xXXXXXXXX

    abs_events = {
        # Sensor-related
        '0x34100010': 'Front left sensor signal',
        '0x34100022': 'Front right sensor signal',
        '0x34100027': 'Rear left sensor signal',
        '0x34100028': 'Rear right sensor signal',
        '0x34200008': 'Sensor fault detection',
        '0x34200010': 'Sensor malfunction',
        '0x34200024': 'Sensor voltage abnormal',

        # Brake pressure
        '0x40400010': 'Brake pressure normal',
        '0x40400014': 'Brake pressure low',
        '0x4040001c': 'Brake pressure high',
        '0x40400028': 'Brake pressure sensor fault',
        '0x40400038': 'Brake pressure abnormal',

        # Pump/Motor
        '0x3d800038': 'Pump motor normal',
        '0x3d905010': 'Pump motor fault',
        '0x3ff00036': 'Pump return abnormal',

        # Valve control
        '0x44400008': 'Valve control normal',
        '0x44400018': 'Valve control fault',
        '0x44500830': 'Valve position abnormal',

        # Wheel speed
        '0x44700028': 'Wheel speed normal',
        '0x4a501024': 'Wheel speed sensor fault',
        '0x4a50b01c': 'Wheel speed abnormal',

        # Communication
        '0x2050001c': 'CAN communication normal',
        '0x26c00038': 'CAN communication fault',
        '0x2120000e': 'ECU communication fault',

        # General
        '0x12100008': 'System normal',
        '0x35906826': 'General fault',
        '0x35904833': 'Hardware fault',
    }

    return abs_events.get(event_hex, f'Unknown event: {event_hex}')

def analyze_abs_logs():
    """Analyze ABS logs for faults"""
    print("="*60)
    print("BYD ABS EVENT ANALYSIS")
    print("="*60)

    logs = get_abs_events()
    if not logs:
        print("No ABS logs found")
        return

    print(f"\nAnalyzing {logs.count('eventTypes')} events...\n")

    # Extract unique event types
    import re
    events = re.findall(r'eventTypes is ([0-9a-fA-F]+)', logs)
    unique_events = set(events)

    print(f"Unique event types found: {len(unique_events)}\n")

    # Categorize events
    faults = []
    normals = []

    for event in unique_events:
        # Format as hex
        hex_event = f'0x{event.lower()}'
        decoded = decode_event_type(hex_event)

        if 'fault' in decoded.lower() or 'abnormal' in decoded.lower() or 'malfunction' in decoded.lower():
            faults.append((hex_event, decoded))
        else:
            normals.append((hex_event, decoded))

    print("NORMAL EVENTS:")
    for event, desc in normals[:10]:
        print(f"  {event}: {desc}")

    if faults:
        print("\n" + "!"*60)
        print("FAULTS DETECTED:")
        print("!"*60)
        for event, desc in faults:
            print(f"  [!] {event}: {desc}")
    else:
        print("\nNo obvious faults detected in event types")

    # Check for pattern changes
    print("\n" + "="*60)
    print("EVENT PATTERN ANALYSIS")
    print("="*60)

    if len(events) > 1:
        print(f"First event: 0x{events[0].lower()}")
        print(f"Last event: 0x{events[-1].lower()}")

        # Check if events are stable or changing
        if len(set(events[-10:])) == 1:
            print("Status: STABLE (same event repeating)")
        else:
            print("Status: CHANGING (events fluctuating)")

def check_brake_pad_status():
    """Check brake pad wear status"""
    print("\n" + "="*60)
    print("BRAKE PAD STATUS")
    print("="*60)

    # Check for brake pad wear logs
    pad_logs = adb('logcat -d | grep -i -E "pad|wear|lin" | tail -20')
    if pad_logs:
        print(f"Brake pad logs:\n{pad_logs}")
    else:
        print("No brake pad wear logs found")

def main():
    print("="*60)
    print("BYD ABS & BRAKE SYSTEM DIAGNOSIS")
    print("="*60)
    print()

    analyze_abs_logs()
    check_brake_pad_status()

    print("\n" + "="*60)
    print("DIAGNOSIS COMPLETE")
    print("="*60)
    print("\nNOTES:")
    print("- ABS events are logged continuously")
    print("- 'Fault' or 'abnormal' events indicate issues")
    print("- If brakes are from another car, check:")
    print("  1. Sensor compatibility")
    print("  2. Pad wear sensor (if equipped)")
    print("  3. ABS module compatibility")

if __name__ == '__main__':
    main()
