"""
Data Augmentation for Bottle Inspection Dataset
Automatically generates multiple variations from each image
to increase dataset size and improve model accuracy

Usage:
    python augment_dataset.py
"""

import os
import cv2
import numpy as np
from pathlib import Path
import random
from datetime import datetime

def augment_image(image, augmentation_type):
    """
    Apply specific augmentation to image

    Args:
        image: Input image (numpy array)
        augmentation_type: Type of augmentation to apply

    Returns:
        Augmented image
    """

    if augmentation_type == 'flip_horizontal':
        return cv2.flip(image, 1)

    elif augmentation_type == 'flip_vertical':
        return cv2.flip(image, 0)

    elif augmentation_type == 'rotate_15':
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w/2, h/2), 15, 1.0)
        return cv2.warpAffine(image, M, (w, h), borderValue=(255, 255, 255))

    elif augmentation_type == 'rotate_minus_15':
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w/2, h/2), -15, 1.0)
        return cv2.warpAffine(image, M, (w, h), borderValue=(255, 255, 255))

    elif augmentation_type == 'rotate_30':
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w/2, h/2), 30, 1.0)
        return cv2.warpAffine(image, M, (w, h), borderValue=(255, 255, 255))

    elif augmentation_type == 'brightness_up':
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:,:,2] = np.clip(hsv[:,:,2] * 1.2, 0, 255)
        return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

    elif augmentation_type == 'brightness_down':
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:,:,2] = np.clip(hsv[:,:,2] * 0.8, 0, 255)
        return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

    elif augmentation_type == 'contrast':
        lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        l = cv2.equalizeHist(l)
        return cv2.cvtColor(cv2.merge([l,a,b]), cv2.COLOR_LAB2BGR)

    elif augmentation_type == 'blur':
        return cv2.GaussianBlur(image, (5, 5), 0)

    elif augmentation_type == 'sharpen':
        kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
        return cv2.filter2D(image, -1, kernel)

    elif augmentation_type == 'noise':
        noise = np.random.normal(0, 10, image.shape).astype(np.uint8)
        return cv2.add(image, noise)

    elif augmentation_type == 'zoom_in':
        h, w = image.shape[:2]
        crop = int(h * 0.1)
        cropped = image[crop:h-crop, crop:w-crop]
        return cv2.resize(cropped, (w, h))

    elif augmentation_type == 'zoom_out':
        h, w = image.shape[:2]
        border = int(h * 0.1)
        return cv2.copyMakeBorder(
            image, border, border, border, border,
            cv2.BORDER_CONSTANT, value=[255, 255, 255]
        )

    return image


def augment_dataset(input_dir, output_dir, augmentations_per_image=5):
    """
    Augment all images in dataset

    Args:
        input_dir: Path to original dataset (new_dataset/)
        output_dir: Path to save augmented dataset
        augmentations_per_image: Number of augmented versions per original
    """

    augmentation_types = [
        'flip_horizontal',
        'rotate_15',
        'rotate_minus_15',
        'rotate_30',
        'brightness_up',
        'brightness_down',
        'contrast',
        'blur',
        'sharpen',
        'noise',
        'zoom_in',
        'zoom_out'
    ]

    total_original = 0
    total_augmented = 0

    # Process each category (Good, Defective)
    for category in ['Good', 'Defective']:
        input_path = Path(input_dir) / category
        output_path = Path(output_dir) / category
        output_path.mkdir(parents=True, exist_ok=True)

        if not input_path.exists():
            print(f"[WARNING] Category '{category}' not found at {input_path}, skipping")
            continue

        # Get all image files
        image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp']
        images = []
        for ext in image_extensions:
            images.extend(list(input_path.glob(ext)))
            images.extend(list(input_path.glob(ext.upper())))

        if not images:
            print(f"[WARNING] No images found in {input_path}")
            continue

        print(f"\n{'='*60}")
        print(f"Processing {category}: {len(images)} original images")
        print(f"{'='*60}")

        category_original = 0
        category_augmented = 0

        for img_path in images:
            # Read image
            img = cv2.imread(str(img_path))
            if img is None:
                print(f"[ERROR] Failed to read: {img_path.name}")
                continue

            original_name = img_path.stem

            # Save original to output folder
            cv2.imwrite(str(output_path / f"{original_name}_original.jpg"), img)
            category_original += 1

            # Create augmented versions
            selected_augmentations = random.sample(
                augmentation_types,
                min(augmentations_per_image, len(augmentation_types))
            )

            aug_count = 0
            for aug_type in selected_augmentations:
                try:
                    augmented = augment_image(img.copy(), aug_type)
                    output_name = f"{original_name}_aug_{aug_type}.jpg"
                    cv2.imwrite(str(output_path / output_name), augmented)
                    aug_count += 1
                    category_augmented += 1
                except Exception as e:
                    print(f"[ERROR] Augmentation '{aug_type}' failed for {original_name}: {e}")

            print(f"[OK] {original_name}: 1 original + {aug_count} augmented = {aug_count + 1} total")

        total_images = len(list(output_path.glob('*.jpg')))
        print(f"\n{category} Summary:")
        print(f"  Original: {category_original}")
        print(f"  Augmented: {category_augmented}")
        print(f"  Total: {total_images}")

        total_original += category_original
        total_augmented += category_augmented

    return total_original, total_augmented


if __name__ == "__main__":
    # Configuration
    INPUT_DIR = "new_dataset"
    OUTPUT_DIR = "augmented_dataset"
    AUGMENTATIONS_PER_IMAGE = 5  # Increase for more variety (max 12)

    print("=" * 60)
    print("Data Augmentation Tool for Bottle Inspection")
    print("=" * 60)
    print(f"\nConfiguration:")
    print(f"  Input:  {INPUT_DIR}")
    print(f"  Output: {OUTPUT_DIR}")
    print(f"  Augmentations per image: {AUGMENTATIONS_PER_IMAGE}")
    print(f"\nStarted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Check if input directory exists
    if not Path(INPUT_DIR).exists():
        print(f"\n[ERROR] Input directory '{INPUT_DIR}' not found!")
        print(f"   Please ensure your dataset is in the '{INPUT_DIR}' folder")
        print(f"   with 'Good' and 'Defective' subdirectories")
        exit(1)

    # Check for required subdirectories
    good_exists = (Path(INPUT_DIR) / "Good").exists()
    defective_exists = (Path(INPUT_DIR) / "Defective").exists()

    if not good_exists and not defective_exists:
        print(f"\n[ERROR] No 'Good' or 'Defective' folders found in '{INPUT_DIR}'")
        print(f"   Expected structure:")
        print(f"   {INPUT_DIR}/")
        print(f"   ├── Good/")
        print(f"   │   ├── image1.jpg")
        print(f"   │   └── image2.jpg")
        print(f"   └── Defective/")
        print(f"       ├── image1.jpg")
        print(f"       └── image2.jpg")
        exit(1)

    # Run augmentation
    try:
        original_count, augmented_count = augment_dataset(
            INPUT_DIR,
            OUTPUT_DIR,
            AUGMENTATIONS_PER_IMAGE
        )

        print("\n" + "=" * 60)
        print("[SUCCESS] Augmentation Complete!")
        print("=" * 60)

        print(f"\nResults:")
        print(f"  Original images: {original_count}")
        print(f"  Augmented images: {augmented_count}")
        print(f"  Total images: {original_count + augmented_count}")
        print(f"  Multiplication factor: {(original_count + augmented_count) / max(original_count, 1):.1f}x")

        print(f"\nOutput location: {OUTPUT_DIR}/")

        # Count by category
        good_count = len(list(Path(OUTPUT_DIR).glob('Good/*.jpg')))
        defective_count = len(list(Path(OUTPUT_DIR).glob('Defective/*.jpg')))

        print(f"\nFinal dataset breakdown:")
        print(f"  Good: {good_count} images")
        print(f"  Defective: {defective_count} images")
        print(f"  Total: {good_count + defective_count} images")

        # Estimate accuracy improvement
        total = good_count + defective_count
        if total < 100:
            accuracy_estimate = "75-80%"
        elif total < 300:
            accuracy_estimate = "80-85%"
        elif total < 500:
            accuracy_estimate = "85-90%"
        elif total < 1000:
            accuracy_estimate = "90-93%"
        else:
            accuracy_estimate = "93-96%"

        print(f"\nEstimated model accuracy with this dataset: {accuracy_estimate}")

        print(f"\n{'='*60}")
        print("Next steps:")
        print("  1. Review augmented images in output folder")
        print("  2. Update train_model.py to use 'augmented_dataset'")
        print("  3. Run: python backend/train_model.py")
        print("  4. Test improved model accuracy!")
        print("=" * 60)

    except Exception as e:
        print(f"\n[ERROR] Augmentation failed")
        print(f"   {str(e)}")
        import traceback
        traceback.print_exc()
        exit(1)
