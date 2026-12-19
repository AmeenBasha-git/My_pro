"""
Interactive Training Data Capture Tool
Capture bottle images for training dataset using webcam

Controls:
    SPACE - Capture image
    R - Start/Stop recording mode (auto-capture every 2 seconds)
    C - Change category (Good/Defective)
    B - Change bottle ID
    ESC - Exit

Usage:
    python capture_training_data.py
"""

import cv2
import os
from datetime import datetime
from pathlib import Path
import time

class DataCapturer:
    def __init__(self, save_dir="training_data_capture"):
        self.save_dir = save_dir
        self.category = "Good"
        self.bottle_id = "bottle_01"
        self.count = 0
        self.recording = False
        self.last_capture_time = 0
        self.auto_capture_interval = 2.0  # seconds

        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

        # Create directories
        Path(f"{save_dir}/Good").mkdir(parents=True, exist_ok=True)
        Path(f"{save_dir}/Defective").mkdir(parents=True, exist_ok=True)

        # Check camera
        if not self.cap.isOpened():
            raise Exception("Could not open camera!")

    def capture_image(self, frame):
        """Save captured image to disk"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.save_dir}/{self.category}/{self.category}_{self.bottle_id}_{timestamp}_{self.count:04d}.jpg"

        cv2.imwrite(filename, frame)
        self.count += 1

        print(f"✓ Captured: {filename}")
        return filename

    def draw_ui(self, frame):
        """Draw UI overlays on frame"""
        h, w = frame.shape[:2]

        # Semi-transparent overlay
        overlay = frame.copy()

        # Top bar - black
        cv2.rectangle(overlay, (0, 0), (w, 60), (0, 0, 0), -1)

        # Bottom bar - black
        cv2.rectangle(overlay, (0, h-80), (w, h), (0, 0, 0), -1)

        # Blend
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

        # Title
        cv2.putText(frame, "Training Data Capture",
                    (10, 35), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)

        # Category and bottle ID
        category_color = (0, 255, 0) if self.category == "Good" else (0, 0, 255)
        cv2.putText(frame, f"Category: {self.category}",
                    (w-350, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, category_color, 2)

        cv2.putText(frame, f"Bottle: {self.bottle_id} | Count: {self.count}",
                    (10, h-25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        # Recording indicator
        if self.recording:
            # Blinking red circle
            if int(time.time() * 2) % 2 == 0:
                cv2.circle(frame, (w-30, 30), 15, (0, 0, 255), -1)
            cv2.putText(frame, "RECORDING",
                       (w-180, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Controls help
        controls = [
            "SPACE: Capture",
            "R: Auto-record",
            "C: Category",
            "B: Bottle ID",
            "ESC: Exit"
        ]

        x_start = 10
        for i, control in enumerate(controls):
            cv2.putText(frame, control,
                       (x_start + i*150, h-50),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

        # Center crosshair
        center_x, center_y = w//2, h//2
        cv2.line(frame, (center_x-30, center_y), (center_x+30, center_y), (0, 255, 0), 2)
        cv2.line(frame, (center_x, center_y-30), (center_x, center_y+30), (0, 255, 0), 2)
        cv2.circle(frame, (center_x, center_y), 50, (0, 255, 0), 2)

        return frame

    def toggle_category(self):
        """Switch between Good and Defective"""
        self.category = "Defective" if self.category == "Good" else "Good"
        print(f"\n→ Category changed to: {self.category}")

    def change_bottle_id(self):
        """Prompt for new bottle ID"""
        print(f"\nCurrent bottle: {self.bottle_id}")
        new_id = input("Enter new bottle ID (e.g., bottle_02): ").strip()
        if new_id:
            self.bottle_id = new_id
            self.count = 0  # Reset count for new bottle
            print(f"→ Bottle ID changed to: {self.bottle_id}")

    def run(self):
        """Main capture loop"""
        print("=" * 60)
        print("Training Data Capture Tool")
        print("=" * 60)
        print(f"\nSaving to: {self.save_dir}/")
        print(f"Category: {self.category}")
        print(f"Bottle ID: {self.bottle_id}")
        print("\nControls:")
        print("  SPACE    - Capture image")
        print("  R        - Start/Stop auto-recording (captures every 2 sec)")
        print("  C        - Change category (Good/Defective)")
        print("  B        - Change bottle ID")
        print("  ESC      - Exit")
        print("\nTips for best results:")
        print("  - Use consistent lighting")
        print("  - Center bottle in crosshair")
        print("  - Capture from multiple angles (rotate bottle)")
        print("  - Use auto-record mode for smooth rotation captures")
        print("=" * 60)

        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Failed to capture frame")
                break

            # Auto-capture in recording mode
            current_time = time.time()
            if self.recording and (current_time - self.last_capture_time) >= self.auto_capture_interval:
                self.capture_image(frame.copy())
                self.last_capture_time = current_time

                # Flash effect
                flash = frame.copy()
                cv2.rectangle(flash, (0, 0), (frame.shape[1], frame.shape[0]),
                             (255, 255, 255), -1)
                cv2.addWeighted(flash, 0.3, frame, 0.7, 0, frame)

            # Draw UI
            display_frame = self.draw_ui(frame.copy())

            # Show frame
            cv2.imshow('Training Data Capture', display_frame)

            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF

            # SPACE - Manual capture
            if key == ord(' '):
                self.capture_image(frame.copy())

                # Flash effect
                flash = frame.copy()
                cv2.rectangle(flash, (0, 0), (frame.shape[1], frame.shape[0]),
                             (255, 255, 255), -1)
                cv2.addWeighted(flash, 0.5, frame, 0.5, 0, flash)
                flash = self.draw_ui(flash)
                cv2.imshow('Training Data Capture', flash)
                cv2.waitKey(100)

            # R - Toggle recording
            elif key == ord('r') or key == ord('R'):
                self.recording = not self.recording
                self.last_capture_time = current_time
                status = "STARTED" if self.recording else "STOPPED"
                print(f"\n→ Auto-recording {status}")

            # C - Change category
            elif key == ord('c') or key == ord('C'):
                self.toggle_category()

            # B - Change bottle ID
            elif key == ord('b') or key == ord('B'):
                self.recording = False  # Stop recording during input
                cv2.destroyAllWindows()
                self.change_bottle_id()
                cv2.namedWindow('Training Data Capture')

            # ESC - Exit
            elif key == 27:
                break

        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()

        # Summary
        good_count = len(list(Path(f"{self.save_dir}/Good").glob("*.jpg")))
        defective_count = len(list(Path(f"{self.save_dir}/Defective").glob("*.jpg")))

        print("\n" + "=" * 60)
        print("Capture Session Complete!")
        print("=" * 60)
        print(f"\nImages captured:")
        print(f"  Good: {good_count}")
        print(f"  Defective: {defective_count}")
        print(f"  Total: {good_count + defective_count}")
        print(f"\nSaved to: {self.save_dir}/")
        print("\nNext steps:")
        print("  1. Review captured images")
        print("  2. Run augmentation: python augment_dataset.py")
        print("  3. Retrain model: python backend/train_model.py")
        print("=" * 60)


if __name__ == "__main__":
    try:
        capturer = DataCapturer(save_dir="training_data_capture")
        capturer.run()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
