# BYD DiLink System - Comprehensive Architecture Analysis

## 🏗️ System Overview

### What is DiLink?
DiLink is BYD's proprietary infotainment and vehicle operating system that powers BYD's electric and hybrid vehicles. It's based on Android but heavily modified with BYD-specific features, security layers, and vehicle integration.

## 📱 DiLink Versions

### DiLink 1.0 & 2.0 (Early Models)
- **Base**: Android 4.x - 6.x
- **Models**: Early BYD electric vehicles
- **Features**: Basic infotainment, limited connectivity
- **Security**: Basic Android security
- **Status**: Legacy, limited research

### DiLink 3.0 (Current Mainstream)
- **Base**: Android 10 (API 29)
- **Hardware**: Qualcomm QCM6125 (SM6125 Trinket)
- **Architecture**: ARM64, 8 cores
- **RAM**: ~3.5 GB
- **Kernel**: 4.14.117-perf
- **Models**: 
  - BYD Dolphin 25/26
  - BYD Atto 3
  - BYD Seal
  - Most global models 2020-2025
- **Features**: 
  - Advanced infotainment
  - OTA updates (COTA/FOTA/OTG)
  - NFC digital key
  - Advanced CAN integration
  - 75+ BYD-specific packages
- **Security**: 
  - Bootloader: **Unlocked** (ro.boot.flash.locked=0)
  - Verified Boot: Orange (unlocked)
  - Master Password: BYD6125F
- **Research Status**: **Excellent** - well documented

### DiLink 4.0 (Transition)
- **Base**: Android 11-12
- **Models**: Some 2024-2025 models
- **Features**: Enhanced security, improved UI
- **Security**: Improved bootloader security
- **Research Status**: Limited

### DiLink 5.0 (Latest)
- **Base**: Android 12-13
- **Models**: 
  - BYD Leopard 3 (Fangchengbao Bao 3)
  - BYD Sealion 7
  - Latest 2025-2026 models
- **Features**: 
  - Enhanced performance
  - Advanced AI features
  - Improved security
- **Security**: Improved bootloader and verified boot
- **Research Status**: Emerging - apps available (BYDMate)

## 🔧 Hardware Architecture

### DiLink 3.0 Hardware Specifications
```
SoC: Qualcomm QCM6125 (SM6125 Trinket)
Architecture: ARM64, 8 cores
CPU: 4x Cortex-A53 + 4x Cortex-A53
GPU: Adreno 610
RAM: ~3.5 GB
Storage: 64 GB eMMC
Display: Up to 15.6" rotating screen
Audio: Multi-channel audio system
Camera: Panoramic camera (some models)
Sensors: 8 parking radar sensors
```

### Network Interfaces
```
WiFi: 192.168.10.10 (default IP)
ADB Port: 5555
CarPlay Port: 7000 (root access on some models)
IDD-IDPS Port: 12406 (localhost)
CAN Bus: 500 kbps
Bluetooth: BLE + Classic
```

### CAN Bus Integration
```
Network Topology: Bus or star
Speed: 500 kbps
Protocols: CAN 2.0, CAN FD
Modules Connected:
- Battery Management System (BMS)
- Motor Controller
- Brake System (ABS/ESP)
- Airbag System
- Body Control Module (BCM)
- Infotainment System
- Instrument Cluster
```

## 🔐 Security Architecture

### Security Layers

#### Layer 1: Basic Android Security
- Standard Android permissions
- App sandboxing
- SELinux (Security-Enhanced Linux)
- Verified Boot (Orange on DiLink 3.0)

#### Layer 2: BYD-Specific Security
- Custom permissions: BYDAUTO_*
- Package signature verification
- Country-specific restrictions
- Online verification for some functions

#### Layer 3: Network Security
- WiFi encryption (WPA2)
- Bluetooth pairing
- API authentication
- Cloud communication encryption

#### Layer 4: Hardware Security
- Bootloader status (Unlocked on DiLink 3.0)
- Secure Boot (Orange on DiLink 3.0)
- Hardware security modules (some models)

### Known Vulnerabilities

#### Critical (CVSS 9.8)
- **CVE-2024-46442**: Authentication bypass via brute-force
- **Affected**: DiLink v3.0 to v4.0
- **Exploit**: 2-byte seed/key brute-force
- **Impact**: Full system access

#### High (CVSS 8.1)
- **CVE-2025-28169**: CAN traffic hijacking
- **Affected**: QIN PLUS DM-i
- **Exploit**: URL modification, unencrypted broadcast
- **Impact**: Remote CAN access

#### Medium
- **CVE-2025-7020**: Log dump encryption bypass
- **Affected**: DiLink 3.0 OS
- **Exploit**: Weak encryption implementation
- **Impact**: PII and location data exposure

#### Other Security Issues
- Bootloader unlocked (DiLink 3.0)
- Permission bypass via BydPermissionContext
- COTA authentication cracked (HMAC-SHA256)
- Browser blob download bypass (Chromium 113)
- Universal master password (BYD6125F)

## 🚪 Access Methods

### 1. ADB Access

#### Method 1: Secret Code
```
Code: *#91532547#*
Access: Phone dialer in infotainment
Result: IMEI display and verification menu
Bypass: QR code via BYD Secret tool
```

#### Method 2: Factory Reset Button
```
Access: System > Version
Action: Press "Factory Reset" text 10 times
Result: Service menu with ADB enable
Models: BYD Shark, some newer models
```

#### Method 3: Steering Wheel Buttons
```
Access: Hold Mute + Mode Switch buttons
Duration: 2+ seconds
Result: Service mode activation
Models: Song Plus DM-i, some others
```

#### ADB Connection
```bash
# WiFi connection
adb connect 192.168.10.10:5555

# USB connection (if available)
adb devices

# Shell access
adb shell

# File transfer
adb push file.apk /sdcard/
adb pull /sdcard/file.txt
```

### 2. CAN Bus Access

#### OBD2 Port (Easiest)
```
Location: Under dashboard, driver's side
Pins: 6 (CAN H), 14 (CAN L)
Speed: 500 kbps
Tools: OBD2 scanner, CAN analyzer
```

#### Direct CAN Connection (Advanced)
```
Access: Behind infotainment or ECU connectors
Requirement: CAN interface hardware
Risk: High (requires disassembly)
```

#### ADB CAN Access
```
Method: app_process + reflection
Access: ADB shell
Result: CAN bus read/write
Models: DiLink 3.0
```

### 3. Service Menus

#### Main Service Menu
```
Code: *#91532547#*
Features: IMEI, verification, ADB enable
```

#### Engineering Mode
```
Code: *#*#3646633#*#*
Features: System info, hardware tests, network diagnostics
```

#### Transport Mode Toggle
```
Code: *#*#87278#*#*
Features: Enable/disable transport mode
```

## 📦 System Components

### BYD-Specific Packages (DiLink 3.0)
```
75+ documented packages with 100+ custom BYDAUTO_* permissions

Key Packages:
- com.byd.auto.* (Main BYD packages)
- com.byd.dilink.* (DiLink system)
- com.byd.bms.* (Battery management)
- com.byd.can.* (CAN communication)
- com.byd.nfc.* (NFC digital key)
- com.byd.ota.* (OTA updates)
- com.byd.avas.* (AVAS system)
```

### Custom Permissions
```
BYDAUTO_* permissions (100+ documented):
- BYDAUTO_BATTERY_READ
- BYDAUTO_MOTOR_CONTROL
- BYDAUTO_CAN_READ
- BYDAUTO_CAN_WRITE
- BYDAUTO_NFC_ACCESS
- BYDAUTO_OTA_UPDATE
- ... and 90+ more
```

### System Services
```
Key Services:
- upgrade_server (OTA updates)
- COTA service (Cloud OTA)
- FOTA service (Firmware OTA)
- OTG service (OTG updates)
- NFC service (Digital key)
- CAN service (Vehicle communication)
```

## 🔄 Update Mechanisms

### COTA (Cloud OTA)
```
Purpose: Over-the-air updates
Authentication: HMAC-SHA256 (cracked)
Security: Character-shifted secret key
Status: Authentication method reverse engineered
```

### FOTA (Firmware OTA)
```
Purpose: Firmware updates
Method: Via upgrade_server
Security: Requires authentication
```

### OTG (OTG Updates)
```
Purpose: USB-based updates
Method: USB drive with update files
Security: Signature verification
```

### USB Updates
```
Purpose: Manual updates
Method: Service menu or dealer tools
Security: BYD VDS2100 required
```

## 🎯 Capabilities

### Vehicle Control via API
```
Remote Commands:
- Lock/Unlock doors
- Climate control (HVAC)
- Horn/Lights
- Charging control
- Pre-conditioning
- Window control (some models)
- Seat heating/ventilation (some models)
```

### Diagnostics
```
System Information:
- Battery status (SOC, SOH, cell voltages)
- Motor status (temperature, power)
- Charging status (rate, time)
- Climate status (temperature, mode)
- Tire pressure
- Error codes (DTC)
- Real-time telemetry
```

### CAN Bus Access
```
Documented CAN Signals: 200+
Key Signals:
- Battery voltage/current
- Motor speed/torque
- Vehicle speed
- Brake status
- Steering angle
- Door status
- Light status
- ... and 190+ more
```

### AC Control
```
Documented Methods: 40+
Capabilities:
- Temperature control (zones 1, 2, 4)
- Fan speed control
- Mode selection (recirculate, fresh, etc.)
- Auto mode
- Remote start/stop
- Timer functions (10-30 min)
```

## 🔬 Reverse Engineering Status

### Well Documented (DiLink 3.0)
- ✅ Bootloader status
- ✅ Security vulnerabilities
- ✅ ADB access methods
- ✅ CAN bus protocol
- ✅ Permission system
- ✅ OTA mechanisms
- ✅ NFC digital key
- ✅ AVAS/AVAH systems
- ✅ Audio architecture
- ✅ Camera system

### Partially Documented (DiLink 4.0)
- ⚠️ Basic architecture
- ⚠️ Some security features
- ⚠️ Limited CAN documentation
- ❌ Bootloader status
- ❌ Full vulnerability analysis

### Emerging (DiLink 5.0)
- ⚠️ Basic apps available
- ⚠️ API integration
- ❌ Security analysis
- ❌ CAN documentation
- ❌ Bootloader status

## 🛡️ Security Recommendations

### For Owners
1. **Keep Updated**: Install security patches
2. **Monitor Access**: Review connected devices
3. **Secure WiFi**: Use strong passwords
4. **Limit ADB**: Disable when not needed
5. **Monitor Apps**: Review installed applications

### For Researchers
1. **Ethical Research**: Obtain proper authorization
2. **Responsible Disclosure**: Report vulnerabilities
3. **Safety First**: Don't compromise safety systems
4. **Backup Always**: Before modifications
5. **Document Everything**: For reproducibility

### For BYD
1. **Patch CVEs**: Address known vulnerabilities
2. **Improve Bootloader**: Lock on production devices
3. **Strengthen Auth**: Improve authentication mechanisms
4. **Encrypt CAN**: Add CAN bus encryption
5. **Bug Bounty**: Implement vulnerability reward program

## 📊 Comparison with Other Systems

### vs Tesla
```
BYD DiLink:
- Based on Android
- More open (unlocked bootloader)
- Less mature security
- More research available

Tesla:
- Custom Linux-based
- More closed
- More mature security
- Less research available
```

### vs Other Chinese EVs
```
BYD DiLink:
- Most open system
- Best documentation
- Most vulnerabilities found
- Largest research community

NIO/XPeng:
- More closed
- Less documentation
- Fewer vulnerabilities found
- Smaller research community
```

## 🔮 Future Developments

### Expected in DiLink 6.0
- Enhanced security
- Improved AI features
- Better CAN encryption
- More advanced OTA
- Enhanced digital key

### Research Needs
- DiLink 4.0 security analysis
- DiLink 5.0 reverse engineering
- CAN bus encryption analysis
- Improved security tools
- Better documentation

## 📚 Key Resources

### Documentation
- wheregoes/byd-dolphin-hacking (DiLink 3.0)
- BYDcar/BYDRepairManual (Firmware)
- zgsnj123/BYD_headunit_vuls (Security)

### Tools
- jkaberg/pyBYD (API client)
- ahmada3mar/BYD (ADB enable)
- meatpiHQ/wican-fw (CAN adapter)

### Community
- GitHub BYD research community
- BYD owner forums
- Automotive security researchers

---
**Last Updated**: 2026-07-02
**Status**: Comprehensive Analysis
**Focus**: DiLink 3.0 (Best Documented)
**Research**: Ongoing for newer versions
