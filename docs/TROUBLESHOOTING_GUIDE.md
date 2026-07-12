# BYD Vehicle Troubleshooting Guide

## 🚨 Common Issues & Solutions

### 1. Vehicle Won't Start

#### Symptoms
- No response when pressing START button
- Dashboard lights don't illuminate
- No crank or motor engagement

#### Diagnostic Steps
1. **Check Battery**
   - 12V battery voltage (should be 12.6V+)
   - Battery terminals clean and tight
   - No corrosion on terminals

2. **Check Key Fob**
   - Key fob battery (CR2032)
   - Key fob in vehicle
   - Try backup key or NFC card

3. **Check Safety Systems**
   - Gear selector in Park/Neutral
   - Brake pedal pressed
   - Hood and doors closed

4. **Check Error Codes**
   - Connect OBD2 scanner
   - Read DTC (Diagnostic Trouble Codes)
   - Document all codes

#### Solutions
- **Low 12V Battery**: Charge or replace
- **Key Fob Dead**: Replace battery
- **Safety Interlock**: Ensure all conditions met
- **Error Codes**: Refer to specific code section

### 2. Limited Speed (Transport Mode)

#### Symptoms
- Vehicle limited to 30 km/h
- "Transport Mode" message displayed
- Normal acceleration but speed limited

#### Diagnostic Steps
1. **Check Transport Mode Status**
   - Use CAN Command Tools (if available)
   - Check via service menu
   - Confirm transport mode active

2. **Check Odometer**
   - Some models disable after 20-60 km
   - May need to drive minimum distance

#### Solutions
##### Method 1: Door Button + PIN
1. Press driver door button 5 seconds
2. Enter PIN: 1111
3. Confirm transport mode disable

##### Method 2: CAN Command Tools
1. Access service menu: `*#91532547#*`
2. Navigate to CAN Command Tools
3. Find Transport Mode option
4. Disable via menu

##### Method 3: Steering Wheel (Some Models)
1. Turn off vehicle
2. Hold Mute + Mode Switch buttons
3. Hold for 2+ seconds
4. Listen for beep confirmation

##### Method 4: Dealer Tool
1. Contact BYD dealer
2. Use VDS2100 diagnostic tool
3. Disable transport mode

### 3. Infotainment System Issues

#### Symptoms
- Screen frozen or unresponsive
- System rebooting randomly
- Apps not working
- No sound output

#### Diagnostic Steps
1. **Soft Reset**
   - Hold power button 10+ seconds
   - Or press reset button (if available)

2. **Check Storage**
   - Available storage space
   - Delete unnecessary apps/media

3. **Check for Updates**
   - System update available
   - Update via WiFi

4. **Check Error Logs**
   - ADB access: `adb logcat`
   - Look for crash reports

#### Solutions
- **Soft Reset**: Hold power button
- **Factory Reset**: Settings > System > Reset
- **Update**: Install latest firmware
- **ADB Access**: Use ADB for advanced troubleshooting

### 4. Battery/Charging Issues

#### Symptoms
- Reduced range
- Slow charging
- Battery not charging
- Battery warning lights

#### Diagnostic Steps
1. **Check SOC (State of Charge)**
   - Current charge percentage
   - Compare with expected range

2. **Check SOH (State of Health)**
   - Battery capacity vs. original
   - Requires diagnostic tool

3. **Check Cell Balance**
   - Individual cell voltages
   - Look for weak cells

4. **Check Charging System**
   - Charging cable condition
   - Charging station status
   - Charging port condition

#### Solutions
- **Cell Imbalance**: Battery balancing via BMS
- **Charging Port**: Clean or replace
- **Charging Cable**: Replace if damaged
- **Battery Degradation**: May need battery replacement

### 5. Motor/Powertrain Issues

#### Symptoms
- Loss of power
- Unusual noises
- Warning lights
- Vehicle won't move

#### Diagnostic Steps
1. **Check Motor Temperature**
   - Normal operating temperature
   - Overheating indication

2. **Check Inverter Status**
   - Error codes via OBD2
   - Inverter temperature

3. **Check Power Output**
   - Actual vs. expected power
   - Current/voltage readings

#### Solutions
- **Overheating**: Let system cool, check cooling
- **Inverter Fault**: Professional diagnosis
- **Motor Fault**: Professional diagnosis
- **Software Update**: May fix some issues

### 6. Brake System Issues

#### Symptoms
- Reduced braking
- Brake warning light
- Unusual brake feel
- ABS activation

#### Diagnostic Steps
1. **Check Brake Fluid**
   - Fluid level
   - Fluid condition

2. **Check Brake Pads**
   - Pad thickness
   - Wear indicators

3. **Check ABS/ESP**
   - Wheel speed sensors
   - ABS module status

#### Solutions
- **Low Fluid**: Top up or find leak
- **Worn Pads**: Replace pads
- **Sensor Fault**: Replace sensor
- **ABS Module**: Professional diagnosis

### 7. Climate Control Issues

#### Symptoms
- No heat/cooling
- Weak airflow
- Unusual noises
- Temperature not accurate

#### Diagnostic Steps
1. **Check Refrigerant**
   - Pressure levels
   - Leaks

2. **Check Blower Motor**
   - Operation at all speeds
   - Air filter condition

3. **Check Actuators**
   - Door operation
   - Temperature blend door

#### Solutions
- **Low Refrigerant**: Recharge system
- **Blower Motor**: Replace if faulty
- **Actuator**: Replace faulty actuator
- **Filter**: Replace cabin air filter

### 8. Tire Pressure Monitoring

#### Symptoms
- TPMS warning light
- Incorrect pressure readings
- No readings from some sensors

#### Diagnostic Steps
1. **Check Actual Pressures**
   - Manual pressure gauge
   - Compare with TPMS readings

2. **Check Sensor Status**
   - Battery in sensors
   - Sensor communication

3. **Relearn Procedure**
   - May need sensor relearn

#### Solutions
- **Low Pressure**: Inflate to specification
- **Sensor Battery**: Replace sensor
- **Relearn**: Perform relearn procedure
- **Faulty Sensor**: Replace sensor

## 🔧 Advanced Diagnostics

### ADB Diagnostics

#### Connection
```bash
adb connect 192.168.10.10:5555
adb shell
```

#### Useful Commands
```bash
# View system logs
adb logcat

# Check device info
adb shell getprop

# Check running processes
adb shell ps

# Check storage
adb shell df

# Install APK
adb install app.apk

# Pull files
adb pull /sdcard/file.txt
```

### CAN Bus Diagnostics

#### Connection
- Use OBD2 port (easiest)
- Or direct CAN connection

#### Monitoring
- Monitor CAN IDs for vehicle status
- Look for error frames
- Analyze periodic messages

### Error Code Reference

#### Powertrain Codes (P0XXX)
- **P0A0D**: High voltage system interlock
- **P0A0E**: Hybrid/EV battery system
- **P0A0F**: Engine start failed
- **P0A80**: Replace hybrid battery pack

#### Body Codes (B0XXX)
- **B1XXX**: Body electrical
- **B2XXX**: Airbag system

#### Chassis Codes (C0XXX)
- **C0XXX**: Brake system
- **C1XXX**: Suspension/Steering

#### Network Codes (U0XXX)
- **U0XXX**: Network communication
- **U1XXX**: Manufacturer specific

## 📋 Preventive Maintenance

### Regular Checks
- **Weekly**: Tire pressure, fluid levels
- **Monthly**: Battery charge, software updates
- **Quarterly**: Brake inspection, tire rotation
- **Annually**: Full diagnostic scan

### Software Updates
- Check for updates monthly
- Install via WiFi or dealer
- Backup before major updates
- Read release notes

### Battery Care
- Avoid frequent 0-100% charging
- Keep between 20-80% for daily use
- Use scheduled charging
- Monitor battery health

## 🚨 Emergency Procedures

### Vehicle Won't Move
1. Check gear selector (Park/Neutral)
2. Check brake pedal
3. Check for error messages
4. Try restart (power cycle)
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
3. Document all warning lights
4. Check error codes
5. Consult manual or dealer

## 📞 Professional Help

### When to Contact Dealer
- Safety system warnings
- Airbag lights
- Brake system warnings
- Battery warnings
- Motor/powertrain warnings
- Recalls or TSBs

### Information to Provide
- VIN number
- Model and year
- Mileage
- Symptoms description
- Error codes
- Steps already taken

---
**Last Updated**: 2026-07-02
**Status**: Comprehensive Guide
**Next Update**: Based on new issues discovered
