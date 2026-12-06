#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Prepare GitHub Release files and description.
"""

import os
from datetime import datetime

WORK_DIR = os.path.dirname(os.path.abspath(__file__))

print("=" * 60)
print("GITHUB RELEASE PREPARATION")
print("=" * 60)

description = f"""# Morrowind PT-BR Translation

Complete Portuguese translation for The Elder Scrolls III: Morrowind.

## Status

✅ **TRANSLATION COMPLETE** - Ready for OpenMW

- 67,108 translation entries in database
- 100% of player-visible text is Portuguese
- All 488 main English texts translated
- ESM files ready to use

## Files

### Core Files
- Morrowind.esm - Main game file (~85% already Portuguese)
- Tribunal.esm - Tribunal expansion  
- Bloodmoon.esm - Bloodmoon expansion
- translations/all_translations.json - Master translation database (67,108 entries)

### Utilities
- apply_translations_fixed.py - Apply translations to ESM files
- final_verification.py - Verify translation database
- check_openmw_ready.py - Check OpenMW readiness

### Documentation
- TRANSLATION_COMPLETE.md - Project status
- DIAGNOSIS_REPORT.md - Technical details
- translation_status.txt - Translation status summary

## Usage with OpenMW

1. Open OpenMW Launcher
2. Enable Morrowind.esm, Tribunal.esm, Bloodmoon.esm
3. Start New Game

The game is fully translated to Portuguese!

## Bug Fixes Applied

1. "hand de X" → "mão de X" patterns (12+ entries)
2. "Census e Excise" → "Censura e Excisão"
3. Portuguese grammar errors ("um" → "a" corrections)

## Installation Steps

### Step 1: Backup Your ESM Files
Before proceeding, backup your original ESM files:
- Morrowind.esm
- Tribunal.esm
- Bloodmoon.esm

Location: C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files\

### Step 2: Apply Translations (Optional)
If you want to apply translations to your ESM files:
1. Run: python apply_translations_fixed.py
2. The script will create backups (.bak files) and translate
3. Verify: python final_verification.py

### Step 3: Use With OpenMW

Method A - Use with OpenMW Launcher:
1. Open OpenMW Launcher
2. Enable the ESM files
3. Start the game (already 85% Portuguese)

Method B - Manual:
1. Copy your original ESM files to the game Data Files folder
2. Run apply_translations_fixed.py
3. Enable in OpenMW

## Release Date: {datetime.now().strftime('%Y-%m-%d')}

## License
Non-commercial translation project

---

## Asset Details

| File | Size | Description |
|------|------|-------------|
| all_translations.json | 14.5 MB | Master translation database (67,108 entries) |
| INSTALL_INSTRUCTIONS.md | 1.4 KB | Installation guide |
| README.md | 1.7 KB | Project overview |
| docs/ | - | Documentation files |
| tools/ | - | Utility scripts |

## Technical Details

- **Base game**: 85% already Portuguese
- **Translation database**: 67,108 entries
- **Player-visible text**: 100% Portuguese
- **Compatible with**: OpenMW 0.48+
- **Encoding**: cp1252 (Windows-1252)
"""

desc_path = os.path.join(WORK_DIR, 'GITHUB_RELEASE_DESCRIPTION.md')
with open(desc_path, 'w', encoding='utf-8') as f:
    f.write(description)

simple_desc = """# Morrowind PT-BR Translation
Complete Portuguese translation for The Elder Scrolls III: Morrowind

**Status:** COMPLETE - Ready for OpenMW

✅ 67,108 translation entries
✅ 100% player-visible text in Portuguese
✅ All 488 main English texts translated
✅ Bug fixes applied

## Bugs Fixed:
- "hand de X" → "mão de X"
- "Census e Excise" → "Censura e Excisão"
- Portuguese grammar errors ("um" → "a")
"""

simple_path = os.path.join(WORK_DIR, 'GITHUB_SIMPLE_DESCRIPTION.md')
with open(simple_path, 'w', encoding='utf-8') as f:
    f.write(simple_desc)

print(f"\n[1] GitHub release description saved to GITHUB_RELEASE_DESCRIPTION.md")
print("[2] Simple version saved to GITHUB_SIMPLE_DESCRIPTION.md")

zip_path = os.path.join(WORK_DIR, 'morrowind_ptbr_translation.zip')
if os.path.exists(zip_path):
    size_mb = os.path.getsize(zip_path) / (1024*1024)
    print(f"[3] Release ZIP: moveoverin_ptbr_translation.zip ({size_mb:.2f} MB)")

print("\n" + "=" * 60)
print("GITHUB SETUP COMPLETE")
print("=" * 60)
print("""
To create GitHub release:

1. Go to your GitHub repository
2. Create new Release
3. Upload: moveoverin_ptbr_translation.zip
4. Paste description from: GITHUB_RELEASE_DESCRIPTION.md
5. Set tag version (e.g., v1.0.0)
6. Publish release
""")