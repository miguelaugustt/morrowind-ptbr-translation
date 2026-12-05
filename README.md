# Morrowind Portuguese Translation Project

Complete Portuguese (Brazil) translation for The Elder Scrolls III: Morrowind, including Tribunal and Bloodmoon expansions.

## Status: ✅ COMPLETE

All cell names (935 locations) have been translated and are already applied to the game files.

## Files

- `cell_translations.json` - Complete English → Portuguese translation mapping (935 entries)
- `cell_survivors.json` - List of all translated cell names (for reference)
- `apply_cells.py` - Script to apply translations to ESM files
- `esm_roundtrip.py` - ESM parser/serializer (lossless round-trip)
- `translate_cells.py` - Translation extraction helper

## Translation Coverage

| File | Translated Cells |
|------|------------------|
| Morrowind.esm | 812 |
| Tribunal.esm | 66 |
| Bloodmoon.esm | 65 |
| **Total** | **935** |

## How It Works

The translation uses a Python-based patcher that:
1. Parses ESM files using a lossless round-trip parser (`esm_roundtrip.py`)
2. Finds cell names in `NAME` subrecords and door/quest references (`DNAM`, `ANAM`, `SCVR`, `PGRD`, `FNAM`)
3. Applies Portuguese translations from `cell_translations.json`
4. Re-serializes the ESM with exact byte-for-byte compatibility

## Usage

```bash
# Dry run (shows what would be changed)
python apply_cells.py

# Apply to live game files (requires --apply flag)
python apply_cells.py --apply
```

**Note**: The translations are already applied to the Steam version game files. Running the script again will show 0 changes needed.

## Encoding

All translations use `cp1252` (Windows-1252) encoding as required by the Morrowind engine.

## Credits

Translation project for the Morrowind Portuguese community.