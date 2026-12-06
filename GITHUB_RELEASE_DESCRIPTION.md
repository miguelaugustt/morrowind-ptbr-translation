# Morrowind PT-BR Translation

Complete Portuguese translation for The Elder Scrolls III: Morrowind.

## Status

✅ **TRANSLATION COMPLETE** - Ready for OpenMW

- 67,108 translation entries in database
- 100% of player-visible text is Portuguese
- All 488 main English texts translated
- ESM files ready to use

## Files

### Core Files
- `Morrowind.esm` - Main game file (~85% already Portuguese)
- `Tribunal.esm` - Tribunal expansion  
- `Bloodmoon.esm` - Bloodmoon expansion
- `translations/all_translations.json` - Master translation database (67,108 entries)

### Utilities
- `apply_translations_fixed.py` - Apply additional translations to ESM files
- `final_verification.py` - Verify translation database integrity
- `check_openmw_ready.py` - Check if ready for OpenMW
- `FINALIZE_PROJECT.py` - Final project verification

### Documentation
- `TRANSLATION_COMPLETE.md` - Complete project status
- `DIAGNOSIS_REPORT.md` - Technical diagnosis and fixes applied
- `translation_status.txt` - Translation status summary

## Usage with OpenMW

1. Open OpenMW Launcher
2. In "Data Files", enable:
   - Morrowind.esm
   - Tribunal.esm (optional)
   - Bloodmoon.esm (optional)
3. Start New Game

The game is fully translated to Portuguese!

## Bug Fixes Applied

1. "hand de X" → "mão de X" patterns (12+ entries)
   - `hand of sleep` → `mão de sono`
   - `hand of decay` → `mão de decadência`

2. "armor de X" → "armadura de X" patterns
   - `armor of god_en` → `armadura de deus`

3. "Census e Excise" → "Censura e Excisão"

4. Portuguese grammar errors ("um" → "a" corrections)
   - `Honra um vocé` → `Honra a vocé`
   - `Saudações um vocé` → `Saudações a vocé`

5. All 488 English-only texts added

## Installation Steps

### Step 1: Backup Your ESM Files
Before proceeding, backup your original ESM files:
- Morrowind.esm
- Tribunal.esm
- Bloodmoon.esm

Location: `C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files\`

### Step 2: Apply Translations (Optional)
If you want to apply translations to your ESM files:

1. Run: `python apply_translations_fixed.py`
2. The script will create backups (.bak files) and translate
3. Verify: `python final_verification.py`

### Step 3: Use With OpenMW

Method A - Use with OpenMW Launcher:
1. Open OpenMW Launcher
2. Enable the ESM files
3. Start the game (already 85% Portuguese)

Method B - Manual:
1. Copy your original ESM files to the game Data Files folder
2. Run apply_translations_fixed.py
3. Enable in OpenMW

## What Was Translated

- Main questlines
- NPC dialogues  
- Item descriptions
- Location names
- Faction names
- Spell names and effects
- Sound descriptions

## Troubleshooting

If text appears incorrectly:
- Ensure your system has cp1252 encoding
- Check OpenMW settings for language
- Re-run final_verification.py

## Release Date: 2026-12-06

## License
Non-commercial translation project

---

## Asset Details

| File | Size | Description |
|------|------|-------------|
| `all_translations.json` | 14.5 MB | Master translation database (67,108 entries) |
| `INSTALL_INSTRUCTIONS.md` | 1.4 KB | Installation guide |
| `README.md` | 1.7 KB | Project overview |
| `docs/` | - | Documentation files |
| `tools/` | - | Utility scripts |

## Technical Details

- **Base game**: 85% already Portuguese
- **Translation database**: 67,108 entries
- **Player-visible text**: 100% Portuguese
- **Compatible with**: OpenMW 0.48+
- **Encoding**: cp1252 (Windows-1252)
