#!/bin/bash
# Script to apply the new UI design

echo "🎨 Applying new Industrial Inspection UI design..."

# Backup original files
echo "📦 Creating backups..."
cp src/App.jsx src/App.backup.jsx
cp src/CameraInspection.jsx src/CameraInspection.backup.jsx
cp src/main.jsx src/main.backup.jsx
cp src/styles.css src/styles.backup.css

# Apply new files
echo "✨ Applying new design files..."
cp src/App-v2.jsx src/App.jsx
cp src/CameraInspection-v2.jsx src/CameraInspection.jsx
cp src/main-v2.jsx src/main.jsx
cp src/styles-v2.css src/styles.css

echo "✅ New UI design applied successfully!"
echo ""
echo "To test: npm run dev"
echo "To rollback: bash rollback-ui.sh"
