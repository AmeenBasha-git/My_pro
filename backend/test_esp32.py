"""
ESP32 Hardware Test Script
Tests serial communication with ESP32 controller

Usage:
    python test_esp32.py
"""

import time
from esp32_bridge import ESP32Bridge

def main():
    print("=" * 50)
    print("ESP32 Hardware Test")
    print("=" * 50)

    # Create bridge instance
    # IMPORTANT: Change COM3 to match your system!
    # Windows: Check Device Manager → Ports
    # Linux: Run: ls /dev/ttyUSB*
    # Mac: Run: ls /dev/cu.*
    esp32 = ESP32Bridge(port="COM3", baud=115200)

    # Try to connect
    print("\n1. Connecting to ESP32...")
    if not esp32.connect():
        print("\n❌ Connection failed!")
        print("\nTroubleshooting:")
        print("  1. Is ESP32 plugged into USB?")
        print("  2. Is the correct port specified?")
        print("  3. Is Arduino Serial Monitor closed?")
        print("  4. Try a different USB cable")
        return

    print("✓ Connection successful!")

    # Test GOOD result
    print("\n2. Testing GOOD classification...")
    esp32.send({
        "decision": "GOOD",
        "confidence": 0.9523,
        "confidence_percent": 95.23,
        "filename": "test-good-bottle.jpg"
    })
    print("   Expected: Green LED ON, Relay CLICK")
    time.sleep(3)

    # Test DEFECTIVE result
    print("\n3. Testing DEFECTIVE classification...")
    esp32.send({
        "decision": "DEFECTIVE",
        "confidence": 0.8845,
        "confidence_percent": 88.45,
        "filename": "test-defective-bottle.jpg"
    })
    print("   Expected: Red LED ON, Buzzer BEEPS 3x")
    time.sleep(4)

    # Test UNKNOWN result
    print("\n4. Testing UNKNOWN classification...")
    esp32.send({
        "decision": "UNKNOWN",
        "confidence": 0.6234,
        "confidence_percent": 62.34,
        "filename": "test-unknown-bottle.jpg"
    })
    print("   Expected: Yellow LED ON, Buzzer BEEPS 1x")
    time.sleep(3)

    # Test rapid sequence
    print("\n5. Testing rapid sequence...")
    for i in range(3):
        result = "GOOD" if i % 2 == 0 else "DEFECTIVE"
        esp32.send({
            "decision": result,
            "confidence": 0.90 + (i * 0.02),
            "confidence_percent": 90.0 + (i * 2.0),
            "filename": f"rapid-test-{i}.jpg"
        })
        print(f"   Sent: {result}")
        time.sleep(1)

    # Cleanup
    print("\n6. Disconnecting...")
    esp32.disconnect()

    print("\n" + "=" * 50)
    print("✅ Test complete!")
    print("=" * 50)
    print("\nIf all LEDs lit up correctly, your hardware is ready! 🎉")
    print("\nNext steps:")
    print("  1. Close this test script")
    print("  2. Start backend: python -m uvicorn main:app --reload")
    print("  3. Start frontend: npm run dev")
    print("  4. Upload bottle images and watch the magic! ✨")

if __name__ == "__main__":
    main()
