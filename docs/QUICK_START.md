# BYD Diagnostic & Repair System - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### 1. Verify Installation
```bash
cd "C:\Users\FIX 11\Desktop\BYD reaper"
python --version  # Should be Python 3.14.5
git --version     # Should be Git 2.54.0
```

### 2. Test ADB
```bash
cd tools/platform-tools
adb.exe version
```

### 3. Run Diagnostic Script
```bash
cd scripts
python byd_diagnostics.py
```

## 🔌 Connecting to Your BYD Vehicle

### Method 1: WiFi ADB (Recommended)
```bash
# 1. Enable vehicle WiFi
# 2. Connect PC to vehicle WiFi
# 3. Run ADB connection
cd tools/platform-tools
adb.exe connect 192.168.10.10:5555
adb.exe shell
```

### Method 2: USB ADB (If Available)
```bash
# 1. Connect USB cable to vehicle
# 2. Enable USB debugging in service menu
# 3. Run ADB
cd tools/platform-tools
adb.exe devices
```

## 🔓 Enabling ADB Access

### Step 1: Access Service Menu
1. Open **Phone** app in vehicle infotainment
2. Dial: `*#91532547#*`
3. Note the **IMEI number** displayed

### Step 2: Generate Password
1. Visit: https://ahmada3mar.github.io/BYD/
2. Enter your **IMEI number**
3. **Important**: Sync vehicle time with website time
4. Copy one of the **4 codes** provided

### Step 3: Enter Code
1. Enter the code in vehicle verification menu
2. Navigate to **Test Tools**
3. Enable **Debug on WiFi**

### Step 4: Connect
```bash
adb connect 192.168.10.10:5555
```

## 🛠️ Common Tasks

### Install APK via ADB
```bash
adb connect 192.168.10.10:5555
adb install your_app.apk
```

### Pull System Logs
```bash
adb connect 192.168.10.10:5555
adb logcat > vehicle_logs.txt
```

### Get Device Information
```bash
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
```

### File Transfer
```bash
# Push file to vehicle
adb push local_file.txt /sdcard/

# Pull file from vehicle
adb pull /sdcard/vehicle_file.txt ./
```

## 🔍 Transport Mode Issues

### Check Transport Mode Status
1. Access service menu: `*#91532547#*`
2. Navigate to **CAN Command Tools**
3. Look for **Transport Mode** status

### Disable Transport Mode

#### Method 1: Door Button + PIN
1. Press driver door button for 5 seconds
2. Enter PIN: `1111`
3. Confirm disable

#### Method 2: CAN Command Tools
1. Access **CAN Command Tools** in service menu
2. Find **Transport Mode** option
3. Change from **Transport** to **Normal**

#### Method 3: Steering Wheel (Some Models)
1. Turn off vehicle
2. Hold **Mute + Mode Switch** buttons
3. Hold for 2+ seconds
4. Listen for beep confirmation

## 📊 OBD2 Diagnostics

### Connect OBD2 Scanner
1. Locate OBD2 port (under dashboard, driver's side)
2. Connect OBD2 scanner
3. Read error codes (DTC)
4. Document all codes

### Common PIDs for BYD
```
SOC (State of Charge): Battery percentage
SOH (State of Health): Battery health
Battery Voltage: Main battery voltage
Battery Current: Charge/discharge current
Motor Temperature: Electric motor temp
Ambient Temperature: Outside temperature
```

## 🐛 Troubleshooting

### ADB Won't Connect
```
Problem: adb connect fails
Solutions:
1. Check WiFi connection to vehicle
2. Verify vehicle IP (usually 192.168.10.10)
3. Ensure ADB debugging is enabled
4. Check firewall settings
5. Try USB connection if available
```

### Service Menu Won't Open
```
Problem: *#91532547#* doesn't work
Solutions:
1. Try from vehicle phone app (not your phone)
2. Try alternative code: *#*#3646633#*#*
3. Try factory reset button method
4. Check vehicle firmware version
```

### Transport Mode Won't Disable
```
Problem: Can't disable transport mode
Solutions:
1. Try all three methods above
2. Contact BYD dealer with VDS2100 tool
3. Check for error codes via OBD2
4. May require professional diagnosis
```

## 📚 Documentation Structure

```
BYD reaper/
├── docs/
│   ├── PROJECT_SETUP.md          # Project setup details
│   ├── SECURITY_BYPASSES.md     # Security bypass methods
│   ├── PORT_LOCATIONS.md        # All diagnostic ports
│   ├── TROUBLESHOOTING_GUIDE.md  # Complete troubleshooting
│   └── QUICK_START.md          # This file
├── research/
│   ├── GITHUB_REPOSITORIES.md   # All GitHub repos
│   └── DILINK_ANALYSIS.md       # DiLink system analysis
├── database/
│   ├── secret_codes.json        # All secret codes
│   └── ports_interfaces.json    # Port documentation
├── scripts/
│   └── byd_diagnostics.py      # Diagnostic script
├── tools/
│   └── platform-tools/         # ADB tools
└── repos/                       # Cloned GitHub repos
```

## 🎯 Next Steps

### For Beginners
1. Read `PROJECT_SETUP.md`
2. Study `PORT_LOCATIONS.md`
3. Practice ADB connection
4. Learn basic diagnostic commands

### For Intermediate Users
1. Study `SECURITY_BYPASSES.md`
2. Explore cloned GitHub repos
3. Practice CAN bus analysis
4. Develop custom scripts

### For Advanced Users
1. Contribute to research
2. Develop new tools
3. Document new findings
4. Share with community

## ⚠️ Important Warnings

1. **Backup Always**: Before any modifications
2. **Safety First**: Don't compromise safety systems
3. **Legal Compliance**: Follow local laws
4. **Warranty**: Modifications may void warranty
5. **Professional Help**: For critical issues

## 🆘 Getting Help

### Resources
- GitHub repositories in `repos/` folder
- Documentation in `docs/` folder
- Research findings in `research/` folder
- Database in `database/` folder

### Community
- GitHub BYD research community
- BYD owner forums
- Automotive security researchers

## 📞 Emergency Procedures

### Vehicle Won't Start
1. Check 12V battery
2. Check key fob battery
3. Verify gear in Park/Neutral
4. Check for error codes
5. Contact roadside assistance

### System Crash
1. Wait 5 minutes
2. Attempt restart
3. Check for updates
4. Document error
5. Contact dealer if persists

### Warning Lights
1. Red light: Stop immediately
2. Yellow light: Proceed with caution
3. Document all lights
4. Check error codes
5. Consult manual or dealer

---
**Last Updated**: 2026-07-02
**Status**: Ready to Use
**Version**: 1.0
