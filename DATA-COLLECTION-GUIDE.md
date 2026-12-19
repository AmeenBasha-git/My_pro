# 📸 Data Collection Guide - Improve Model Accuracy

## 🎯 Goal: Collect High-Quality Training Images

**Current dataset:** 29 images (too small!)  
**Target dataset:** 500-2000 images  
**Expected accuracy improvement:** 75% → 95%+

---

## 📊 How Many Images Do You Need?

| Dataset Size | Expected Accuracy | Use Case |
|--------------|-------------------|----------|
| **50-100** | 70-80% | Proof of concept |
| **200-500** | 85-90% | Academic project ⭐ |
| **500-1000** | 90-95% | Production prototype |
| **1000-5000** | 95-98% | Industrial deployment |
| **5000+** | 98%+ | Commercial product |

**Recommendation for your project: 300-500 images**
- 200-300 Good bottles
- 100-200 Defective bottles

---

## 🛠️ Method 1: Capture Your Own Images (Best!) ⭐

### Why This is Best
✅ Domain-specific to your bottles  
✅ Realistic lighting conditions  
✅ Real defect types  
✅ Full control over dataset  
✅ Free!  

### Equipment Needed
- 📱 Smartphone or webcam (what you have is fine!)
- 🏠 Simple setup (table + consistent background)
- 💡 Good lighting (window or desk lamp)
- 🍾 Sample bottles (buy from local store)

### Setup Instructions

#### Basic Photography Setup (5 minutes)

```
┌────────────────────────────────────────┐
│                                        │
│  Light Source (Window or Lamp)        │
│          ↓                             │
│    ┌─────────┐                        │
│    │ Bottle  │  ← White/neutral       │
│    │   ↓     │     background         │
│    └─────────┘                        │
│         ↑                              │
│    Camera/Phone                        │
│    (consistent distance)               │
│                                        │
└────────────────────────────────────────┘
```

**Key principles:**
1. **Consistent distance** - Same distance for all photos
2. **Consistent background** - White paper or plain wall
3. **Consistent lighting** - Same time of day or artificial light
4. **Multiple angles** - Front, back, sides, top

### Step-by-Step Image Capture

#### For Good Bottles (200-300 images)

**What to photograph:**
- ✅ Clean, undamaged bottles
- ✅ Proper labels
- ✅ No scratches or dents
- ✅ Clear, transparent material
- ✅ Proper fill level (if beverage)

**Variety to include:**
1. **Different positions** (20 images per bottle)
   - Rotate 0°, 15°, 30°, 45°, ..., 345°
   - 24 rotation angles = 24 images

2. **Different lighting** (3-5 variations)
   - Bright light
   - Normal light
   - Dim light
   - Side light
   - Back light

3. **Different bottles** (10-15 different bottles)
   - Different brands (if applicable)
   - Different sizes
   - Different colors
   - Different materials

**Example script:**
```
Buy 10 good bottles from store
For each bottle:
  Set up on table
  Take photo at 0°
  Rotate 15°
  Take photo
  Repeat until 360° covered
  = 24 photos per bottle
  
10 bottles × 24 angles = 240 images ✓
```

#### For Defective Bottles (100-200 images)

**How to create realistic defects:**

1. **Label Defects** (30-50 images)
   - Peeling labels (use heat gun carefully)
   - Misaligned labels (reapply label crooked)
   - Wrinkled labels (crumple slightly)
   - Missing labels (remove label)
   - Water-damaged labels (spray with water)

2. **Physical Defects** (30-50 images)
   - Scratches (use sandpaper lightly)
   - Dents (press with tool, DON'T break)
   - Cracks (use broken bottles from recycling)
   - Chips (find at recycling center)

3. **Content Defects** (20-30 images)
   - Wrong fill level (pour out some liquid)
   - Discoloration (food coloring in water)
   - Particles/sediment (add coffee grounds to water)
   - Foam/bubbles (shake bottle)

4. **Cap Defects** (20-30 images)
   - Missing cap
   - Damaged cap (bend slightly)
   - Wrong cap (use different color)
   - Loose cap (partially screwed)

**Safety notes:**
⚠️ Use plastic bottles, not glass (safer)  
⚠️ Work in well-ventilated area  
⚠️ Wear gloves when handling chemicals  
⚠️ Dispose of damaged bottles properly  

### Automated Capture Script

Create `capture_training_data.py`:

```python
"""
Automated image capture for training data
Press SPACE to capture, ESC to exit
"""

import cv2
import os
from datetime import datetime

# Configuration
SAVE_DIR = "new_dataset_collection"
CATEGORY = "Good"  # Change to "Defective" for defects
BOTTLE_ID = "bottle_01"  # Change for each new bottle

# Create directories
os.makedirs(f"{SAVE_DIR}/{CATEGORY}", exist_ok=True)

# Initialize camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

count = 0
print(f"Capturing {CATEGORY} - {BOTTLE_ID}")
print("Press SPACE to capture, ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Show preview
    cv2.putText(frame, f"{CATEGORY} - {BOTTLE_ID} - Count: {count}", 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow('Capture Training Data', frame)
    
    key = cv2.waitKey(1)
    
    # SPACE to capture
    if key == 32:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{SAVE_DIR}/{CATEGORY}/{CATEGORY}_{BOTTLE_ID}_{timestamp}_{count:04d}.jpg"
        cv2.imwrite(filename, frame)
        count += 1
        print(f"✓ Captured: {filename}")
        
        # Visual feedback
        cv2.putText(frame, "CAPTURED!", (400, 400), 
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
        cv2.imshow('Capture Training Data', frame)
        cv2.waitKey(200)  # Brief flash
    
    # ESC to exit
    elif key == 27:
        break

cap.release()
cv2.destroyAllWindows()

print(f"\nTotal images captured: {count}")
print(f"Saved to: {SAVE_DIR}/{CATEGORY}/")
```

**How to use:**
```bash
# Install OpenCV
pip install opencv-python

# Capture good bottles
python capture_training_data.py
# Press SPACE to capture each angle
# Rotate bottle 15° between captures
# Press ESC when done with this bottle

# Change BOTTLE_ID and repeat for next bottle
# Change CATEGORY to "Defective" for defect images
```

---

## 🌐 Method 2: Download from Online Datasets

### Public Datasets for Bottle Inspection

#### 1. **Kaggle Datasets** (Free)

**MVTec Bottle Dataset**
```
URL: https://www.kaggle.com/datasets/ipythonx/mvtec-ad-bottle
Images: 390 images (209 good, 181 defective)
Types: Broken, contaminated, missing cap
License: CC BY-NC-SA 4.0
```

**How to download:**
```bash
# Install Kaggle CLI
pip install kaggle

# Setup API key
# 1. Go to kaggle.com/account
# 2. Create API token
# 3. Download kaggle.json
# 4. Place in ~/.kaggle/ (Linux/Mac) or C:\Users\<name>\.kaggle\ (Windows)

# Download dataset
kaggle datasets download -d ipythonx/mvtec-ad-bottle
unzip mvtec-ad-bottle.zip -d mvtec_bottles
```

**Container/Bottle Defect Dataset**
```
URL: https://www.kaggle.com/datasets/ravirajsinh45/real-life-industrial-dataset-of-casting-product
Images: ~7000 defect images
Types: Various industrial defects
```

#### 2. **Roboflow Universe** (Free)

**Bottle Inspection Datasets**
```
URL: https://universe.roboflow.com/search?q=bottle%20defect
Datasets: Multiple public datasets
Formats: COCO, YOLO, VOC (can convert to classification)
```

**How to download:**
```bash
# Install Roboflow
pip install roboflow

# In Python:
from roboflow import Roboflow
rf = Roboflow(api_key="YOUR_API_KEY")
project = rf.workspace().project("bottle-defect-detection")
dataset = project.version(1).download("folder")
```

#### 3. **Google Open Images** (Free)

**Search for bottles:**
```
URL: https://storage.googleapis.com/openimages/web/index.html
Search: "bottle", "container", "packaging"
Images: Millions available
License: CC BY 4.0
```

**Download with script:**
```bash
# Install downloader
pip install openimages

# Download
openimages download --classes Bottle --limit 1000
```

#### 4. **ImageNet** (Free for research)

**Bottle categories:**
```
URL: https://www.image-net.org/
Categories: Water bottle, beer bottle, wine bottle
Images: ~1000 per category
```

---

## 🎨 Method 3: Data Augmentation (Instant 10x!)

**Generate more images from existing ones!**

### Augmentation Techniques

Create `augment_dataset.py`:

```python
"""
Data Augmentation for Bottle Images
Generates multiple variations from each original image
"""

import os
import cv2
import numpy as np
from pathlib import Path
import random

def augment_image(image, augmentation_type):
    """Apply various augmentations to image"""
    
    if augmentation_type == 'flip_horizontal':
        return cv2.flip(image, 1)
    
    elif augmentation_type == 'flip_vertical':
        return cv2.flip(image, 0)
    
    elif augmentation_type == 'rotate_15':
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w/2, h/2), 15, 1.0)
        return cv2.warpAffine(image, M, (w, h))
    
    elif augmentation_type == 'rotate_minus_15':
        h, w = image.shape[:2]
        M = cv2.getRotationMatrix2D((w/2, h/2), -15, 1.0)
        return cv2.warpAffine(image, M, (w, h))
    
    elif augmentation_type == 'brightness_up':
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        hsv[:,:,2] = np.clip(hsv[:,:,2] * 1.2, 0, 255)
        return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    
    elif augmentation_type == 'brightness_down':
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        hsv[:,:,2] = np.clip(hsv[:,:,2] * 0.8, 0, 255)
        return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    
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
        'brightness_up',
        'brightness_down',
        'contrast',
        'blur',
        'sharpen',
        'noise'
    ]
    
    # Process each category (Good, Defective)
    for category in ['Good', 'Defective']:
        input_path = Path(input_dir) / category
        output_path = Path(output_dir) / category
        output_path.mkdir(parents=True, exist_ok=True)
        
        if not input_path.exists():
            print(f"⚠ {input_path} not found, skipping")
            continue
        
        images = list(input_path.glob('*.jpg')) + list(input_path.glob('*.png'))
        print(f"\nProcessing {category}: {len(images)} images")
        
        for img_path in images:
            # Copy original
            img = cv2.imread(str(img_path))
            if img is None:
                continue
            
            original_name = img_path.stem
            cv2.imwrite(str(output_path / f"{original_name}_original.jpg"), img)
            
            # Create augmented versions
            selected_augmentations = random.sample(
                augmentation_types, 
                min(augmentations_per_image, len(augmentation_types))
            )
            
            for i, aug_type in enumerate(selected_augmentations):
                augmented = augment_image(img, aug_type)
                output_name = f"{original_name}_aug_{aug_type}.jpg"
                cv2.imwrite(str(output_path / output_name), augmented)
            
            print(f"✓ {original_name}: 1 original + {len(selected_augmentations)} augmented")
        
        total_images = len(list(output_path.glob('*.jpg')))
        print(f"✓ {category} total: {total_images} images")

if __name__ == "__main__":
    # Configuration
    INPUT_DIR = "new_dataset"
    OUTPUT_DIR = "augmented_dataset"
    AUGMENTATIONS_PER_IMAGE = 5
    
    print("=" * 60)
    print("Data Augmentation Tool")
    print("=" * 60)
    
    augment_dataset(INPUT_DIR, OUTPUT_DIR, AUGMENTATIONS_PER_IMAGE)
    
    print("\n" + "=" * 60)
    print("✅ Augmentation complete!")
    print(f"Original dataset: {INPUT_DIR}")
    print(f"Augmented dataset: {OUTPUT_DIR}")
    print("=" * 60)
    
    # Count results
    good_count = len(list(Path(OUTPUT_DIR).glob('Good/*.jpg')))
    defective_count = len(list(Path(OUTPUT_DIR).glob('Defective/*.jpg')))
    total = good_count + defective_count
    
    print(f"\nFinal dataset:")
    print(f"  Good: {good_count}")
    print(f"  Defective: {defective_count}")
    print(f"  Total: {total}")
    print(f"\nExpected accuracy improvement: {'85-90%' if total > 200 else '80-85%'}")
```

**Usage:**
```bash
# Install OpenCV
pip install opencv-python numpy

# Run augmentation
python augment_dataset.py

# Your 29 images → 174 images (6x increase!)
# Good: 20 × 6 = 120 images
# Defective: 9 × 6 = 54 images
```

---

## 🤖 Method 4: Synthetic Data Generation (Advanced)

### Using Generative AI

#### Option 1: Stable Diffusion (Free, local)

```python
"""
Generate synthetic bottle defect images using Stable Diffusion
"""

from diffusers import StableDiffusionPipeline
import torch

# Setup (requires GPU)
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
).to("cuda")

# Generate good bottles
prompts_good = [
    "professional product photo of clean transparent plastic water bottle, studio lighting, white background",
    "clear glass bottle with perfect label, no defects, professional photography",
    "pristine beverage bottle on white background, centered, well-lit",
]

# Generate defective bottles
prompts_defective = [
    "damaged plastic bottle with scratches and dents, product photo",
    "bottle with peeling label, defective product, studio lighting",
    "cracked glass bottle, manufacturing defect, white background",
]

for i, prompt in enumerate(prompts_good):
    image = pipe(prompt).images[0]
    image.save(f"synthetic_good_{i}.jpg")

for i, prompt in enumerate(prompts_defective):
    image = pipe(prompt).images[0]
    image.save(f"synthetic_defective_{i}.jpg")
```

#### Option 2: DALL-E / Midjourney (Paid)

**DALL-E 3 prompts:**
```
Good bottles:
- "product photography of perfect transparent plastic water bottle on white background"
- "clean beverage bottle with aligned label, studio lighting, no defects"

Defective bottles:
- "damaged product photo: plastic bottle with scratched surface and bent cap"
- "defective glass bottle with cracked surface and misaligned label"
```

**Cost:** ~$0.04 per image (DALL-E 3)

---

## 📦 Method 5: Partner with Local Business

### Industry Collaboration

**Approach local businesses:**
1. ✅ Bottling companies
2. ✅ Beverage manufacturers  
3. ✅ Packaging facilities
4. ✅ Recycling centers
5. ✅ Quality control labs

**What to ask for:**
- Sample bottles (good and defective)
- Permission to photograph production line
- Access to reject bins
- Quality control images (if available)

**Benefits for them:**
- Free proof-of-concept system
- Potential future automation
- Academic collaboration credit
- Student project support

**Email template:**
```
Subject: Academic Project - Quality Inspection System

Dear [Company Name],

I am [Your Name], a student at [Your College] working on an AI-powered 
quality inspection system for bottle manufacturing.

Would your company be willing to provide:
- Sample bottles (both good and defective)
- Or permission to photograph your products

This is for academic research only. We can:
- Acknowledge your company in our project report
- Share our findings with you
- Provide a demonstration of the system

Thank you for considering this request.

Best regards,
[Your Name]
[Contact Info]
```

---

## 🎯 Best Practices for Training Data

### Image Quality Guidelines

**✅ DO:**
- Use consistent resolution (1280x720 or higher)
- Maintain consistent lighting
- Include multiple angles (360° rotation)
- Capture various backgrounds
- Include edge cases (partially visible, different distances)
- Label accurately and consistently
- Balance classes (similar Good/Defective count)
- Remove blurry or overexposed images
- Include variety (different bottle types)
- Document capture conditions

**❌ DON'T:**
- Mix different object types in same class
- Use heavily compressed/low-quality images
- Capture in extreme low light
- Include people or hands in frame
- Use inconsistent backgrounds within same batch
- Mislabel images
- Have huge class imbalance (90% good, 10% defective)
- Include duplicates
- Use images with watermarks
- Ignore color calibration

### Dataset Organization

```
enhanced_dataset/
├── Good/
│   ├── good_0001.jpg
│   ├── good_0002.jpg
│   ├── ...
│   └── good_0300.jpg  (300 images)
│
├── Defective/
│   ├── defective_0001.jpg
│   ├── defective_0002.jpg
│   ├── ...
│   └── defective_0150.jpg  (150 images)
│
└── metadata.txt  (optional: capture info)
```

### Naming Convention

```
Format: {class}_{source}_{id}_{variation}.jpg

Examples:
good_bottle01_angle000_original.jpg
good_bottle01_angle015_original.jpg
good_bottle01_angle000_brightup.jpg
defective_scratch_001_original.jpg
defective_label_peel_045_aug_flip.jpg
```

---

## 🔄 Retraining Your Model

Once you have more data:

### Step 1: Prepare New Dataset

```bash
# Option A: Use augmented data
python augment_dataset.py

# Option B: Combine multiple sources
mkdir combined_dataset
cp -r augmented_dataset/* combined_dataset/
cp -r mvtec_bottles/* combined_dataset/
cp -r captured_images/* combined_dataset/
```

### Step 2: Update train_model.py

```python
# In backend/train_model.py, change:
DATASET_PATH = BASE_DIR.parent / "combined_dataset"  # New dataset
EPOCHS = 20  # More epochs for more data
BATCH_SIZE = 16  # Larger batch size
```

### Step 3: Train New Model

```bash
cd backend
python train_model.py

# Training will take longer with more data
# Expected time: 15-30 minutes (depending on data size and GPU)
```

### Step 4: Evaluate Improvement

```python
"""
Evaluate model accuracy improvement
"""

import tensorflow as tf
from pathlib import Path

# Load new model
model = tf.keras.models.load_model('models/quality_model_new.keras')

# Load test data (20% held out from training)
test_data = tf.keras.utils.image_dataset_from_directory(
    "combined_dataset",
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=(224, 224),
    batch_size=32
)

# Evaluate
loss, accuracy = model.evaluate(test_data)
print(f"Test Accuracy: {accuracy * 100:.2f}%")

# Compare with old model
old_model = tf.keras.models.load_model('models/quality_model_old.keras')
old_loss, old_accuracy = old_model.evaluate(test_data)
print(f"Old Accuracy: {old_accuracy * 100:.2f}%")
print(f"Improvement: +{(accuracy - old_accuracy) * 100:.2f}%")
```

---

## 📊 Expected Results

| Starting Dataset | Final Dataset | Expected Accuracy | Training Time |
|-----------------|---------------|-------------------|---------------|
| 29 images | 174 (6x augmentation) | 80-85% | 10 mins |
| 29 images | 290 (10x augmentation) | 85-88% | 15 mins |
| 100 real captures | 500 (5x augmentation) | 90-93% | 20 mins |
| 300 real captures | 1500 (5x augmentation) | 93-96% | 30 mins |
| 500+ real captures | 2500+ (5x augmentation) | 95-98% | 45 mins |

---

## 🎓 Recommended Approach for Your Project

### **Quick Win Strategy (2-3 days):**

**Day 1: Augmentation**
```bash
# 1. Augment existing data (30 mins)
python augment_dataset.py
# 29 → 174 images

# 2. Download MVTec dataset (30 mins)
# From Kaggle
# +390 images

# 3. Combine datasets (10 mins)
# Total: ~550 images

# 4. Retrain model (20 mins)
python train_model.py
```

**Day 2-3: Capture Real Images**
```bash
# 1. Buy 10 bottles from store (₹500)
# 2. Photograph each at 24 angles (2 hours)
# 3. Create 20 defect samples (1 hour)
# 4. Augment new captures (30 mins)
# Total: +500 images

# Final dataset: ~1000 images
# Expected accuracy: 92-95%
```

---

## 🛠️ Tools Summary

| Tool | Purpose | Installation |
|------|---------|--------------|
| **capture_training_data.py** | Capture images from webcam | `pip install opencv-python` |
| **augment_dataset.py** | Generate variations | `pip install opencv-python numpy` |
| **Kaggle CLI** | Download datasets | `pip install kaggle` |
| **Roboflow** | Access public datasets | `pip install roboflow` |

---

## ✅ Action Plan

**What to do RIGHT NOW:**

1. **Immediate (< 1 hour):**
   ```bash
   # Augment existing data
   pip install opencv-python numpy
   python augment_dataset.py
   # 29 → 174 images ✓
   ```

2. **Today (< 2 hours):**
   ```bash
   # Download MVTec dataset
   pip install kaggle
   # Setup API key
   kaggle datasets download -d ipythonx/mvtec-ad-bottle
   # +390 images ✓
   ```

3. **This Week (< 4 hours):**
   ```bash
   # Capture your own images
   # Buy 5-10 bottles
   # Use capture_training_data.py
   # +200-500 images ✓
   ```

4. **Retrain (< 30 mins):**
   ```bash
   # Combine all data
   # Run train_model.py
   # Test new accuracy
   # Document improvement ✓
   ```

---

## 📈 Expected Timeline

```
Day 0 (Today):
  ☐ Augment existing data (30 mins)
  ☐ Download public datasets (1 hour)
  ☐ Combine datasets (15 mins)
  ☐ Retrain model (20 mins)
  ✓ 550+ images, 85-88% accuracy

Day 1-2:
  ☐ Buy sample bottles (30 mins)
  ☐ Setup capture station (30 mins)
  ☐ Photograph bottles (2 hours)
  ☐ Create defect samples (1 hour)
  
Day 3:
  ☐ Augment captured images (30 mins)
  ☐ Combine with existing data (15 mins)
  ☐ Final retraining (30 mins)
  ✓ 1000+ images, 92-95% accuracy

Day 4:
  ☐ Test new model
  ☐ Document improvements
  ☐ Update project report
  ✓ Ready for demo!
```

---

## 🎯 Success Metrics

You'll know you have enough data when:

✅ Training accuracy > 95%  
✅ Validation accuracy > 90%  
✅ Test accuracy > 88%  
✅ Model generalizes to new bottles  
✅ Confident predictions (>0.90 probability)  
✅ Minimal overfitting (train ≈ val accuracy)  

---

## 💡 Pro Tips

1. **Quality over quantity** - 300 good images > 1000 poor images
2. **Balance your classes** - Similar number of good/defective
3. **Include edge cases** - Partial views, different angles, various lighting
4. **Augment wisely** - Don't over-augment (diminishing returns)
5. **Document everything** - Note capture conditions, sources
6. **Test incrementally** - Retrain after each batch, see improvement
7. **Keep originals separate** - Don't overwrite original dataset

---

**Ready to improve your model? Start with augmentation - it takes 30 minutes and gives instant results! 🚀**

**Need help with any specific method? Just ask!** 💬
