# BYD Vehicle Diagnostic Ports - Complete Location Guide

## 🗺️ External Access Points

### 1. OBD2 Port (Primary Diagnostic Port)

#### Location
- **Position**: Under dashboard, driver's side
- **Visibility**: May be hidden behind plastic panel
- **Distance**: Approximately 30cm from steering wheel
- **Orientation**: Typically facing downward

#### Specifications
- **Standard**: OBD-II 16-pin connector
- **Pinout**: Standard OBD2 pinout
- **Protocols**: 
  - CAN bus (ISO 15765-4)
  - J1939 (heavy vehicles)
  - ISO 9141-2 (older models)

#### Access Methods
- **OBD2 Scanner**: Generic code readers
- **BYD VDS2100**: Official dealer tool
- **Bluetooth OBD2**: Wireless adapters
- **USB OBD2**: Cable connection

#### Data Available
- ✅ Engine/Motor status
- ✅ Battery status (basic)
- ✅ Error codes (DTC)
- ✅ Real-time sensor data
- ✅ Emission data
- ❌ Proprietary BYD systems (limited)
- ❌ BMS detailed data (limited)
- ❌ Security functions (blocked)

### 2. USB Ports

#### Center Console USB
- **Location**: Center console storage area
- **Type**: USB-A (typically)
- **Purpose**: 
  - Media playback
  - Phone connectivity
  - ADB access (some models)
  - Software updates
- **ADB Access**: Possible on DiLink 3.0+
- **Power Output**: 5V/2.1A typical

#### Dashboard USB
- **Location**: Dashboard area, near infotainment
- **Type**: USB-A
- **Purpose**: 
  - Phone charging
  - Media
  - Android Auto/CarPlay
- **ADB Access**: Limited or disabled

#### Hidden USB Debug Port
- **Location**: Behind infotainment unit
- **Access**: Requires dashboard disassembly
- **Type**: USB or proprietary
- **Purpose**: Factory debugging
- **Risk**: Void warranty

### 3. SD Card Slot

#### Location
- **Primary**: Glove compartment
- **Alternative**: Center console
- **Type**: SD or microSD
- **Purpose**: 
  - Navigation updates
  - Media storage
  - APK sideloading (some models)
- **Capacity**: Up to 32GB typical

#### Sideloading Method
1. Create folder: `Third Party Apps XX` (XX = country code)
2. Place APK files in folder
3. Insert SD card
4. System detects and offers installation

## 🔧 Internal Access Points

### 1. CAN Bus Network

#### Architecture
- **Topology**: Bus or star topology
- **Speed**: 500 kbps (typical)
- **Termination**: 120Ω resistors at ends
- **Protocols**: CAN 2.0, CAN FD (newer)

#### Access Points

##### OBD2 Port (Easiest)
- **CAN Lines**: Pins 6 (CAN H) and 14 (CAN L)
- **Access**: Standard OBD2 connector
- **Limitation**: May not access all networks

##### Behind Infotainment (Medium)
- **Location**: Behind head unit
- **Access**: Remove infotainment unit
- **Connectors**: Multi-pin proprietary
- **Risk**: Medium (disassembly required)

##### Behind Instrument Cluster (Medium)
- **Location**: Behind dashboard cluster
- **Access**: Remove cluster panel
- **Connectors**: Multi-pin
- **Risk**: Medium

##### ECU Connectors (Hard)
- **BMS**: Under rear seat/trunk
- **Motor Controller**: Engine compartment
- **BCM**: Behind dashboard
- **Risk**: High (high voltage areas)

#### CAN Networks
- **Network 1**: Powertrain (Motor, BMS, Inverter)
- **Network 2**: Chassis (Brakes, Steering, Suspension)
- **Network 3**: Body (Lights, Windows, Doors)
- **Network 4**: Infotainment (Head unit, Cluster)

### 2. LIN Bus

#### Purpose
- **Speed**: Up to 20 kbps
- **Usage**: Low-speed control modules
- **Modules**:
  - Window controls
  - Mirror controls
  - Seat controls
  - Steering wheel controls

#### Access
- **Location**: Connected to individual modules
- **Diagnostic**: Limited access
- **Tools**: LIN analyzer required

### 3. Ethernet (Newer Models)

#### Purpose
- **Speed**: 100 Mbps or 1 Gbps
- **Usage**: High-speed data transfer
- **Modules**:
  - Infotainment
  - ADAS systems
  - OTA updates

#### Access
- **Connectors**: RJ45 or proprietary
- **Location**: Behind infotainment
- **Risk**: High

## 📡 Network Access Points

### 1. WiFi

#### Vehicle Hotspot
- **Default IP**: 192.168.10.10
- **Network**: 192.168.10.x
- **SSID**: BYD_[Model]_[VIN]
- **Security**: WPA2 typically
- **Purpose**: 
  - Mobile app connection
  - ADB over WiFi
  - OTA updates
  - Software diagnostics

#### ADB over WiFi
- **Port**: 5555
- **Command**: `adb connect 192.168.10.10:5555`
- **Requirement**: ADB debugging enabled
- **Speed**: Sufficient for diagnostics

### 2. Bluetooth

#### Profiles
- **HFP**: Hands-Free Profile (phone calls)
- **A2DP**: Advanced Audio Distribution (music)
- **SPP**: Serial Port Profile (diagnostics)
- **BLE**: Low Energy (key fob, sensors)

#### Diagnostic Access
- **Method**: SPP with custom app
- **Speed**: Limited
- **Security**: Pairing required

### 3. CarPlay

#### Port
- **Port Number**: 7000
- **Access**: Root access on some models
- **Purpose**: iPhone integration
- **Security**: Authentication required

#### Exploitation Potential
- **Research**: Ongoing
- **Risk**: Medium
- **Status**: Documented root access possible

## 🔐 Hidden/Service Access Points

### 1. Infotainment Unit

#### Behind Screen Access
- **Ports**:
  - USB debug port
  - Serial console (UART)
  - JTAG (development)
- **Access**: Remove infotainment unit
- **Difficulty**: Medium
- **Risk**: Medium (warranty void)

#### Serial Console
- **Baud Rate**: 115200 typical
- **Pins**: TX, RX, GND
- **Purpose**: Boot debugging
- **Access**: Soldering required

### 2. ECU Service Ports

#### BMS Service Port
- **Location**: Under rear seat or trunk
- **Connector**: Proprietary BYD
- **Purpose**: Battery cell balancing
- **Access**: Specialized tools

#### Motor Controller Port
- **Location**: Engine compartment
- **High Voltage**: ⚠️ DANGER
- **Access**: Dealer only
- **Risk**: Very High

### 3. Programming Port

#### Location
- **Position**: Engine compartment or interior
- **Purpose**: ECU programming
- **Access**: BYD VDS2100 only
- **Security**: Authentication required

## 🛠️ Access Tools

### Hardware Tools

#### OBD2 Tools
- **Generic**: ELM327 based scanners
- **Professional**: Autel, Launch, Snap-on
- **BYD Specific**: BYD VDS2100

#### CAN Tools
- **CANalyzer**: Vector (professional)
- **Vehicle Spy**: Intrepid Control
- **USB-CAN**: Various manufacturers

#### JTAG Tools
- **J-Link**: Segger
- **OpenOCD**: Open source
- **Risk**: High

### Software Tools

#### Official
- **BYD VDS2100 Software**: Dealer level
- **BYD Diagnostic App**: Mobile

#### Third-Party
- **Torque Pro**: OBD2 Android
- **FORScan**: Ford/Mazda (some BYD)
- **Python Scripts**: Custom automation

## 📍 Model-Specific Variations

### BYD Atto 3
- **OBD2**: Standard location
- **USB**: Center console
- **ADB**: WiFi port 5555
- **CAN**: DiLink 3.0 architecture

### BYD Dolphin
- **OBD2**: Standard location
- **USB**: Dashboard area
- **ADB**: WiFi port 5555
- **CAN**: DiLink 3.0 architecture

### BYD Seal
- **OBD2**: Standard location
- **USB**: Multiple ports
- **ADB**: WiFi port 5555
- **CAN**: Advanced architecture

### BYD JES
- **OBD2**: Standard location
- **USB**: Unknown (research needed)
- **ADB**: Unknown (research needed)
- **CAN**: Unknown (research needed)

## 🎯 Access Strategy

### Recommended Approach
1. **Start**: OBD2 port (safest)
2. **Progress**: WiFi ADB (if available)
3. **Advanced**: CAN bus access
4. **Expert**: Internal access

### Safety Considerations
- ⚠️ High voltage areas - extreme caution
- ⚠️ Airbag systems - dangerous
- ⚠️ Disconnect battery before internal work
- ⚠️ Use proper ESD protection
- ⚠️ Follow manufacturer guidelines

---
**Last Updated**: 2026-07-02
**Status**: Complete Documentation
**Research**: Ongoing for JES model
