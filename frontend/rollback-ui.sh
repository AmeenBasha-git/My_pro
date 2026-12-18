#!/bin/bash
# Script to rollback to original UI

echo "⏮️  Rolling back to original UI..."

if [ -f src/App.backup.jsx ]; then
  cp src/App.backup.jsx src/App.jsx
  cp src/CameraInspection.backup.jsx src/CameraInspection.jsx
  cp src/main.backup.jsx src/main.jsx
  cp src/styles.backup.css src/styles.css
  echo "✅ Rollback complete"
else
  echo "❌ No backup files found"
fi
