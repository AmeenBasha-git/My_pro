"""
Model Accuracy Verification Script
Tests the trained model on real images and shows detailed results

This helps you verify that the 94% validation accuracy translates to real-world performance.
"""

import os
import json
import numpy as np
from pathlib import Path
from PIL import Image
import tensorflow as tf

# Configuration
MODEL_PATH = "backend/models/quality_model_new.keras"
LABELS_PATH = "backend/models/class_names_new.json"
TEST_DIR = "new_dataset"  # Using your original images as "unseen" test set

def load_model_and_labels():
    """Load the trained model and class labels"""
    print("Loading model...")
    model = tf.keras.models.load_model(MODEL_PATH)

    with open(LABELS_PATH, 'r') as f:
        class_names = json.load(f)

    print(f"[OK] Model loaded: {MODEL_PATH}")
    print(f"[OK] Classes: {class_names}")
    return model, class_names

def predict_image(model, class_names, image_path):
    """
    Make prediction on a single image
    Returns: predicted_class, confidence, all_probabilities
    """
    # Load and preprocess image
    image = Image.open(image_path).convert("RGB").resize((224, 224))
    image_array = np.expand_dims(np.asarray(image, dtype=np.float32), axis=0)

    # Predict
    probabilities = model.predict(image_array, verbose=0)[0]

    # Get prediction
    predicted_index = int(np.argmax(probabilities))
    predicted_class = class_names[predicted_index]
    confidence = float(probabilities[predicted_index])

    return predicted_class, confidence, probabilities

def test_on_dataset(model, class_names, test_dir, threshold=0.75):
    """
    Test model on all images in test directory
    Returns detailed results for verification
    """
    results = {
        'total': 0,
        'correct': 0,
        'incorrect': 0,
        'by_class': {},
        'predictions': []
    }

    for category in ['Good', 'Defective']:
        category_path = Path(test_dir) / category

        if not category_path.exists():
            print(f"[WARNING] {category_path} not found, skipping")
            continue

        # Get all images
        images = list(category_path.glob('*.jpg')) + list(category_path.glob('*.png'))

        print(f"\n{'='*60}")
        print(f"Testing {category} images: {len(images)} files")
        print(f"{'='*60}")

        correct_count = 0

        for img_path in images:
            # Predict
            predicted_class, confidence, probabilities = predict_image(
                model, class_names, img_path
            )

            # Determine decision (same logic as backend)
            label = predicted_class.lower()
            if label == "good" and confidence >= threshold:
                decision = "GOOD"
            elif label == "defective" and confidence >= threshold:
                decision = "DEFECTIVE"
            else:
                decision = "UNKNOWN"

            # Check if correct
            is_correct = (
                (category == "Good" and decision == "GOOD") or
                (category == "Defective" and decision == "DEFECTIVE")
            )

            if is_correct:
                correct_count += 1
                status = "[OK]"
            else:
                status = "[WRONG]"

            # Store result
            result_entry = {
                'filename': img_path.name,
                'true_label': category,
                'predicted': predicted_class,
                'decision': decision,
                'confidence': confidence,
                'correct': is_correct
            }
            results['predictions'].append(result_entry)

            # Print result
            conf_percent = confidence * 100
            print(f"{status} {img_path.name:40s} -> {decision:10s} ({conf_percent:5.1f}%)")

        # Category summary
        accuracy = (correct_count / len(images) * 100) if images else 0
        print(f"\n{category} Accuracy: {correct_count}/{len(images)} = {accuracy:.1f}%")

        results['by_class'][category] = {
            'total': len(images),
            'correct': correct_count,
            'accuracy': accuracy
        }

        results['total'] += len(images)
        results['correct'] += correct_count

    results['incorrect'] = results['total'] - results['correct']
    results['overall_accuracy'] = (results['correct'] / results['total'] * 100) if results['total'] > 0 else 0

    return results

def analyze_confidence_distribution(results):
    """Analyze confidence score distribution"""
    confidences = [p['confidence'] for p in results['predictions']]

    bins = {
        '50-60%': 0,
        '60-70%': 0,
        '70-80%': 0,
        '80-90%': 0,
        '90-100%': 0
    }

    for conf in confidences:
        conf_percent = conf * 100
        if conf_percent < 60:
            bins['50-60%'] += 1
        elif conf_percent < 70:
            bins['60-70%'] += 1
        elif conf_percent < 80:
            bins['70-80%'] += 1
        elif conf_percent < 90:
            bins['80-90%'] += 1
        else:
            bins['90-100%'] += 1

    return bins, np.mean(confidences) * 100

def print_summary(results):
    """Print detailed summary of results"""
    print("\n" + "="*60)
    print("VERIFICATION SUMMARY")
    print("="*60)

    # Overall accuracy
    print(f"\n[OVERALL PERFORMANCE]")
    print(f"  Total images tested: {results['total']}")
    print(f"  Correct predictions: {results['correct']}")
    print(f"  Incorrect predictions: {results['incorrect']}")
    print(f"  Overall Accuracy: {results['overall_accuracy']:.2f}%")

    # By class
    print(f"\n[BY CLASS]")
    for class_name, stats in results['by_class'].items():
        print(f"  {class_name}:")
        print(f"    Accuracy: {stats['accuracy']:.1f}% ({stats['correct']}/{stats['total']})")

    # Confidence analysis
    bins, avg_conf = analyze_confidence_distribution(results)
    print(f"\n[CONFIDENCE DISTRIBUTION]")
    print(f"  Average confidence: {avg_conf:.1f}%")
    for bin_name, count in bins.items():
        bar = '█' * count
        print(f"  {bin_name}: {count:2d} {bar}")

    # Errors
    errors = [p for p in results['predictions'] if not p['correct']]
    if errors:
        print(f"\n[ERRORS - REVIEW THESE]")
        for err in errors:
            print(f"  File: {err['filename']}")
            print(f"    True: {err['true_label']:10s} | Predicted: {err['decision']:10s} ({err['confidence']*100:.1f}%)")

    # Trust assessment
    print(f"\n[TRUST ASSESSMENT]")
    if results['overall_accuracy'] >= 90:
        print("  [EXCELLENT] Model is highly trustworthy!")
        print("     Accuracy matches validation performance.")
    elif results['overall_accuracy'] >= 80:
        print("  [GOOD] Model is reliable for most cases")
        print("    Some edge cases may need review.")
    elif results['overall_accuracy'] >= 70:
        print("  [FAIR] Model needs improvement")
        print("    Consider collecting more training data.")
    else:
        print("  [POOR] Model is not reliable")
        print("    Major retraining needed.")

    print("\n" + "="*60)

def main():
    print("="*60)
    print("MODEL ACCURACY VERIFICATION")
    print("="*60)
    print("\nThis script tests your model on REAL images to verify")
    print("that the 94% validation accuracy is trustworthy.")
    print()

    # Check if test directory exists
    if not Path(TEST_DIR).exists():
        print(f"[ERROR] Test directory not found: {TEST_DIR}")
        print("Please ensure your original dataset exists for testing.")
        return

    # Load model
    try:
        model, class_names = load_model_and_labels()
    except Exception as e:
        print(f"[ERROR] Failed to load model: {e}")
        return

    # Test on dataset
    print(f"\nTesting model on images from: {TEST_DIR}/")
    print("(Using your ORIGINAL images as unseen test set)\n")

    results = test_on_dataset(model, class_names, TEST_DIR)

    # Print summary
    print_summary(results)

    # Save detailed results
    output_file = "model_verification_results.json"
    with open(output_file, 'w') as f:
        # Convert numpy types to native Python for JSON serialization
        json_results = {
            'total': results['total'],
            'correct': results['correct'],
            'incorrect': results['incorrect'],
            'overall_accuracy': float(results['overall_accuracy']),
            'by_class': results['by_class'],
            'predictions': [
                {k: (float(v) if isinstance(v, (np.floating, np.integer)) else v)
                 for k, v in pred.items()}
                for pred in results['predictions']
            ]
        }
        json.dump(json_results, f, indent=2)

    print(f"\nDetailed results saved to: {output_file}")
    print("\n[NEXT STEPS]")
    print("1. Review the errors (if any) to understand model weaknesses")
    print("2. Test on new real-world images you haven't used before")
    print("3. If accuracy is good (>85%), your model is trustworthy!")
    print("4. If accuracy is low, you may need more diverse training data")

if __name__ == "__main__":
    main()
