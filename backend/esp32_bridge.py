"""
ESP32 Serial Communication Bridge
Sends inspection results to ESP32 via USB serial connection
"""

import serial
import json
import time
from threading import Thread, Lock

class ESP32Bridge:
    """Handles serial communication with ESP32 microcontroller"""

    def __init__(self, port="COM3", baud=115200):
        """
        Initialize ESP32 bridge

        Args:
            port: Serial port (COM3 on Windows, /dev/ttyUSB0 on Linux)
            baud: Baud rate (must match ESP32 code, default 115200)
        """
        self.port = port
        self.baud = baud
        self.serial_connection = None
        self.is_connected = False
        self.lock = Lock()

    def connect(self):
        """
        Initialize serial connection to ESP32

        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            self.serial_connection = serial.Serial(
                self.port,
                self.baud,
                timeout=1,
                write_timeout=1
            )
            time.sleep(2)  # Wait for ESP32 to initialize after serial connection
            self.is_connected = True
            print(f"✓ ESP32 connected on {self.port} at {self.baud} baud")
            return True

        except serial.SerialException as e:
            print(f"✗ ESP32 connection failed: {e}")
            print(f"  → Check if ESP32 is plugged into USB port")
            print(f"  → Verify port name: {self.port}")
            print(f"  → Windows: Usually COM3, COM4, etc.")
            print(f"  → Linux: Usually /dev/ttyUSB0")
            print(f"  → Mac: Usually /dev/cu.usbserial-*")
            self.is_connected = False
            return False

        except Exception as e:
            print(f"✗ Unexpected error connecting to ESP32: {e}")
            self.is_connected = False
            return False

    def send(self, data):
        """
        Send inspection result to ESP32

        Args:
            data: Dictionary containing inspection results
                  Required keys: decision, confidence, filename

        Returns:
            bool: True if send successful, False otherwise
        """
        if not self.is_connected or not self.serial_connection:
            print("⚠ ESP32 not connected, skipping hardware output")
            return False

        if not self.serial_connection.is_open:
            print("⚠ Serial port closed, reconnecting...")
            return False

        with self.lock:
            try:
                # Format data as JSON string with newline
                json_data = json.dumps(data) + '\n'

                # Send to ESP32
                self.serial_connection.write(json_data.encode('utf-8'))
                self.serial_connection.flush()  # Ensure data is sent immediately

                print(f"→ ESP32: {data['decision']} ({data['confidence_percent']}%)")
                return True

            except serial.SerialException as e:
                print(f"✗ ESP32 send error: {e}")
                self.is_connected = False
                return False

            except Exception as e:
                print(f"✗ Unexpected send error: {e}")
                return False

    def disconnect(self):
        """Close serial connection cleanly"""
        if self.serial_connection and self.serial_connection.is_open:
            try:
                self.serial_connection.close()
                self.is_connected = False
                print("ESP32 disconnected")
            except Exception as e:
                print(f"Error disconnecting ESP32: {e}")

    def __del__(self):
        """Cleanup on object destruction"""
        self.disconnect()


# Global ESP32 instance
# Change port to match your system:
#   Windows: "COM3", "COM4", etc.
#   Linux: "/dev/ttyUSB0"
#   Mac: "/dev/cu.usbserial-110" (check with: ls /dev/cu.*)
esp32 = ESP32Bridge(port="COM3", baud=115200)
