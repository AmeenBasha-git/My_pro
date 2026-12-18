#!/usr/bin/env node
/**
 * UI Validation Script
 * Checks that all new UI components are correctly configured
 */

import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const checks = [];
let passed = 0;
let failed = 0;

function check(name, testFn) {
  try {
    const result = testFn();
    if (result) {
      console.log(`✅ ${name}`);
      passed++;
    } else {
      console.log(`❌ ${name}`);
      failed++;
    }
  } catch (error) {
    console.log(`❌ ${name}: ${error.message}`);
    failed++;
  }
}

console.log('🧪 Validating UI Redesign...\n');

// File existence checks
console.log('📁 File Existence:');
check('App.jsx exists', () => fs.existsSync(path.join(__dirname, 'src/App.jsx')));
check('Toast.jsx exists', () => fs.existsSync(path.join(__dirname, 'src/Toast.jsx')));
check('CameraInspection.jsx exists', () => fs.existsSync(path.join(__dirname, 'src/CameraInspection.jsx')));
check('styles.css exists', () => fs.existsSync(path.join(__dirname, 'src/styles.css')));
check('main.jsx exists', () => fs.existsSync(path.join(__dirname, 'src/main.jsx')));

// Backup files check
console.log('\n💾 Backup Files:');
check('App.backup.jsx exists', () => fs.existsSync(path.join(__dirname, 'src/App.backup.jsx')));
check('styles.backup.css exists', () => fs.existsSync(path.join(__dirname, 'src/styles.backup.css')));

// Content checks
console.log('\n📝 Content Validation:');

const appContent = fs.readFileSync(path.join(__dirname, 'src/App.jsx'), 'utf-8');
check('App imports Toast', () => appContent.includes('import Toast from'));
check('App uses ConfidenceMeter', () => appContent.includes('ConfidenceMeter'));
check('App has toast state', () => appContent.includes('setToast'));
check('App has drag handlers', () => appContent.includes('handleDragOver'));
check('App has clearFile function', () => appContent.includes('clearFile'));

const stylesContent = fs.readFileSync(path.join(__dirname, 'src/styles.css'), 'utf-8');
check('CSS has animations', () => stylesContent.includes('@keyframes'));
check('CSS has spring easing', () => stylesContent.includes('cubic-bezier'));
check('CSS has glass morphism', () => stylesContent.includes('backdrop-filter'));
check('CSS has toast styles', () => stylesContent.includes('.toast'));
check('CSS has confidence meter', () => stylesContent.includes('.confidence-meter'));
check('CSS has slide animations', () => stylesContent.includes('slideIn'));
check('CSS has reduced motion', () => stylesContent.includes('prefers-reduced-motion'));

const toastContent = fs.readFileSync(path.join(__dirname, 'src/Toast.jsx'), 'utf-8');
check('Toast component exports default', () => toastContent.includes('export default'));
check('Toast has auto-dismiss', () => toastContent.includes('setTimeout'));
check('Toast has icons', () => toastContent.includes('lucide-react'));

const cameraContent = fs.readFileSync(path.join(__dirname, 'src/CameraInspection.jsx'), 'utf-8');
check('Camera has flash effect', () => cameraContent.includes('camera-flash'));
check('Camera has better controls', () => cameraContent.includes('camera-controls'));

// Package.json check
console.log('\n📦 Dependencies:');
const packageJson = JSON.parse(fs.readFileSync(path.join(__dirname, 'package.json'), 'utf-8'));
check('React installed', () => packageJson.dependencies.react);
check('Lucide icons installed', () => packageJson.dependencies['lucide-react']);
check('Vite configured', () => packageJson.devDependencies.vite);

// Scripts check
console.log('\n🔧 Migration Scripts:');
check('apply-new-ui.sh exists', () => fs.existsSync(path.join(__dirname, 'apply-new-ui.sh')));
check('rollback-ui.sh exists', () => fs.existsSync(path.join(__dirname, 'rollback-ui.sh')));

// Documentation check
console.log('\n📚 Documentation:');
check('UI-REDESIGN-README.md exists', () => fs.existsSync(path.join(__dirname, '../UI-REDESIGN-README.md')));
check('test-ui.html exists', () => fs.existsSync(path.join(__dirname, 'test-ui.html')));

// Summary
console.log('\n' + '='.repeat(50));
console.log(`\n📊 Results: ${passed} passed, ${failed} failed`);

if (failed === 0) {
  console.log('\n✅ All validation checks passed! UI is ready to test.');
  console.log('\nNext steps:');
  console.log('1. npm run dev');
  console.log('2. Open http://localhost:5173');
  console.log('3. Test file upload and inspection');
  console.log('4. Check animations are smooth');
  console.log('5. Test responsive layout');
  process.exit(0);
} else {
  console.log('\n❌ Some validation checks failed. Please review the errors above.');
  process.exit(1);
}
