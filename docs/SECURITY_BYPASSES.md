# BYD Security Bypass Methods - Research Documentation

## ⚠️ LEGAL DISCLAIMER
This documentation is for educational and legitimate repair purposes only. Unauthorized access to vehicle systems may be illegal in your jurisdiction and may void warranties. Always obtain proper authorization before accessing vehicle systems.

## 🔓 Documented Security Bypass Methods

### 1. ADB Access Bypass

#### Method 1: Secret Code Access
- **Code**: `*#91532547#*`
- **Access**: Infotainment system phone dialer
- **Result**: Displays IMEI and verification menu
- **Bypass**: QR code verification via online tool
- **Tool**: https://ahmada3mar.github.io/BYD/
- **Models**: Most DiLink 3.0+ vehicles

#### Method 2: Factory Reset Button
- **Access**: System > Version
- **Action**: Press "Factory Reset" text 10 times rapidly
- **Result**: Service menu with ADB enable option
- **Models**: BYD Shark, some newer models
- **Risk**: Low

#### Method 3: Steering Wheel Buttons
- **Access**: Hold Mute + Mode Switch buttons simultaneously
- **Duration**: 2+ seconds
- **Result**: Service mode activation
- **Models**: Song Plus DM-i, some others
- **Risk**: Low

### 2. Transport Mode Bypass

#### Method 1: Door Button + PIN
- **Access**: Press driver door button 5 seconds
- **PIN**: 1111 (default)
- **Result**: Transport mode disable
- **Models**: BYD Seal, some others
- **Risk**: Low

#### Method 2: CAN Command
- **Access**: CAN Command Tools in service menu
- **Requirement**: CAN bus access
- **Result**: Direct transport mode modification
- **Models**: Models with CAN Command Tools
- **Risk**: Medium (requires CAN access)

#### Method 3: Automatic
- **Condition**: Drive 20-60 km
- **Result**: Automatic disable
- **Limitation**: Not useful if speed limited to 30 km/h
- **Models**: Some newer models
- **Risk**: None

### 3. Permission Bypass

#### Method 1: BydPermissionContext
- **Technique**: ContextWrapper that auto-grants BYDAUTO_* permissions
- **Access**: Via ADB or sideloaded app
- **Result**: Bypass permission checks client-side
- **Models**: DiLink 3.0
- **Risk**: Medium

#### Method 2: Browser Blob Download
- **Technique**: Chromium 113 bug
- **Access**: Via vehicle browser
- **Result**: Silent file download to /sdcard/Download/
- **Models**: DiLink 3.0 with Chromium 113
- **Risk**: Low

### 4. APK Sideloading Bypass

#### Method 1: USB Drive
- **Technique**: Place APKs in "Third Party Apps XX" folder
- **Access**: USB drive insertion
- **Result**: Automatic installation
- **Models**: Most DiLink 3.0
- **Risk**: Low

#### Method 2: Package Installer
- **Technique**: Install unlocked PackageInstaller.apk
- **Access**: ADB after security bypass
- **Result**: Unlimited APK installation
- **Models**: DiLink 3.0+
- **Risk**: Medium

#### Method 3: ADB Install
- **Technique**: Direct ADB installation
- **Access**: ADB shell
- **Result**: Direct APK installation
- **Models**: All with ADB access
- **Risk**: Low

### 5. CAN Bus Access

#### Method 1: OBD2 Port
- **Access**: Standard OBD2 port
- **Limitation**: Limited proprietary access
- **Tools**: Standard OBD2 scanners
- **Risk**: Low

#### Method 2: Direct CAN Connection
- **Access**: Behind infotainment or ECU connectors
- **Requirement**: CAN interface hardware
- **Result**: Full CAN bus access
- **Risk**: High (requires disassembly)

#### Method 3: ADB CAN Access
- **Technique**: app_process + reflection
- **Access**: ADB shell
- **Result**: CAN bus read/write
- **Models**: DiLink 3.0
- **Risk**: Medium

### 6. Bootloader Bypass

#### Current Status
- **Bootloader**: Unlocked on DiLink 3.0 (`ro.boot.flash.locked=0`)
- **Verified Boot**: Orange (unlocked)
- **Result**: Custom recovery and ROM possible
- **Models**: DiLink 3.0 (Dolphin, Atto 3, etc.)
- **Risk**: High (may brick system)

### 7. Key Programming Bypass

#### Method 1: BYD VDS2100
- **Access**: Official dealer tool
- **Result**: Full key programming
- **Cost**: $2000-3000
- **Risk**: Low (official method)

#### Method 2: Immobilizer Bypass
- **Status**: Research ongoing
- **Difficulty**: High
- **Risk**: Very High

## 🛡️ Security Layers Analysis

### Layer 1: Basic Access
- **Protection**: Standard OBD2 protocols
- **Bypass Difficulty**: Easy
- **Tools Required**: OBD2 scanner

### Layer 2: Proprietary Systems
- **Protection**: BYD-specific protocols
- **Bypass Difficulty**: Medium
- **Tools Required**: BYD VDS2100 or reverse engineering

### Layer 3: Security Functions
- **Protection**: Encryption and authentication
- **Bypass Difficulty**: Hard
- **Tools Required**: Security vulnerabilities or dealer tools

### Layer 4: Critical Systems
- **Protection**: Hardware security modules
- **Bypass Difficulty**: Very Hard/Impossible
- **Tools Required**: None known

## 🔬 Vulnerability Research

### Known Vulnerabilities
1. **Chromium 113 Blob Download**: Silent file download bypass
2. **BydPermissionContext**: Permission bypass
3. **Transport Mode PIN**: Default PIN (1111)
4. **Master Password**: Universal password (BYD6125F)
5. **Bootloader**: Unlocked by default on DiLink 3.0

### Potential Research Areas
1. **COTA Authentication**: HMAC-SHA256 with shifted key
2. **CAN Bus Encryption**: Protocol analysis
3. **Immobilizer**: Key generation algorithm
4. **OTA Updates**: Update package analysis
5. **Vehicle-to-Everything**: Security protocols

## 📋 Testing Methodology

### Safe Testing Protocol
1. **Backup**: Always backup before modifications
2. **Isolated Environment**: Test on non-production vehicles
3. **Incremental**: Test one function at a time
4. **Monitoring**: Monitor system behavior during tests
5. **Rollback**: Have rollback plan ready

### Risk Assessment
- **Low Risk**: Information gathering, basic diagnostics
- **Medium Risk**: Permission bypass, APK sideloading
- **High Risk**: CAN bus modification, system flashing
- **Very High Risk**: Immobilizer, bootloader modification

## 🚨 Warning Signs
- **Vehicle instability**: Stop immediately
- **Warning lights**: Diagnose before proceeding
- **System crashes**: Revert changes
- **Security alerts**: Investigate cause

## 📚 References
- GitHub BYD research repositories
- Automotive security research papers
- BYD official documentation (where available)
- CAN bus specifications
- Android security documentation

---
**Last Updated**: 2026-07-02
**Status**: Active Research
**Risk Level**: Various - See individual methods
