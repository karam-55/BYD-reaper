#!/usr/bin/env python3
"""
BYD Vehicle Diagnostics Script
Basic diagnostic functions for BYD vehicles
"""

import subprocess
import json
import time
import sys
from pathlib import Path

class BYDDiagnostics:
    def __init__(self):
        self.platform_tools_path = Path(__file__).parent.parent / "tools" / "platform-tools"
        self.database_path = Path(__file__).parent.parent / "database"
        self.results = {}
        
    def check_adb_connection(self):
        """Check if ADB is available and connected"""
        try:
            result = subprocess.run(
                [str(self.platform_tools_path / "adb.exe"), "devices"],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if "device" in result.stdout:
                self.results['adb_status'] = "Connected"
                print("✓ ADB is connected")
                return True
            else:
                self.results['adb_status'] = "Not connected"
                print("✗ ADB not connected")
                return False
        except Exception as e:
            self.results['adb_status'] = f"Error: {str(e)}"
            print(f"✗ ADB error: {e}")
            return False
    
    def connect_to_car(self, ip="192.168.10.10", port="5555"):
        """Connect to BYD vehicle via ADB over WiFi"""
        try:
            print(f"Connecting to {ip}:{port}...")
            result = subprocess.run(
                [str(self.platform_tools_path / "adb.exe"), "connect", f"{ip}:{port}"],
                capture_output=True,
                text=True,
                timeout=15
            )
            
            if "connected" in result.stdout:
                self.results['car_connection'] = f"Connected to {ip}:{port}"
                print(f"✓ Connected to vehicle at {ip}:{port}")
                return True
            else:
                self.results['car_connection'] = f"Failed: {result.stdout}"
                print(f"✗ Connection failed: {result.stdout}")
                return False
        except Exception as e:
            self.results['car_connection'] = f"Error: {str(e)}"
            print(f"✗ Connection error: {e}")
            return False
    
    def get_device_info(self):
        """Get basic device information from connected vehicle"""
        try:
            # Get device properties
            commands = [
                ["adb", "shell", "getprop", "ro.product.model"],
                ["adb", "shell", "getprop", "ro.build.version.release"],
                ["adb", "shell", "getprop", "ro.build.display.id"]
            ]
            
            device_info = {}
            for cmd in commands:
                try:
                    result = subprocess.run(
                        cmd,
                        capture_output=True,
                        text=True,
                        timeout=10
                    )
                    key = cmd[3].split('.')[-1]
                    device_info[key] = result.stdout.strip()
                except:
                    pass
            
            self.results['device_info'] = device_info
            print("Device Information:")
            for key, value in device_info.items():
                print(f"  {key}: {value}")
            
            return device_info
        except Exception as e:
            print(f"✗ Error getting device info: {e}")
            return {}
    
    def run_diagnostics(self):
        """Run basic diagnostic checks"""
        print("=" * 50)
        print("BYD Vehicle Diagnostics")
        print("=" * 50)
        
        # Check ADB
        if not self.check_adb_connection():
            print("\nAttempting to connect to vehicle...")
            if not self.connect_to_car():
                print("\n❌ Cannot connect to vehicle")
                print("Make sure:")
                print("  - Vehicle WiFi is enabled")
                print("  - PC is connected to vehicle WiFi")
                print("  - ADB debugging is enabled in vehicle")
                return self.results
        
        # Get device info
        self.get_device_info()
        
        # Save results
        self.save_results()
        
        return self.results
    
    def save_results(self):
        """Save diagnostic results to file"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        results_file = self.database_path / f"diagnostic_results_{timestamp}.json"
        
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"\n✓ Results saved to: {results_file}")
    
    def load_secret_codes(self):
        """Load secret codes from database"""
        try:
            with open(self.database_path / "secret_codes.json", 'r') as f:
                return json.load(f)
        except:
            print("✗ Could not load secret codes database")
            return {}

def main():
    diagnostics = BYDDiagnostics()
    
    # Run diagnostics
    results = diagnostics.run_diagnostics()
    
    # Display secret codes reference
    print("\n" + "=" * 50)
    print("BYD Secret Codes Reference")
    print("=" * 50)
    
    codes = diagnostics.load_secret_codes()
    if codes:
        for category, items in codes.items():
            print(f"\n{category.upper()}:")
            for key, value in items.items():
                if isinstance(value, dict):
                    print(f"  {key}:")
                    for k, v in value.items():
                        print(f"    {k}: {v}")
                else:
                    print(f"  {key}: {value}")
    
    print("\n" + "=" * 50)
    print("Diagnostics Complete")
    print("=" * 50)

if __name__ == "__main__":
    main()