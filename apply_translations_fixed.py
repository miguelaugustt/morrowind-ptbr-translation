#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Apply all translations to Morrowind ESM files - FIXED VERSION.

CRITICAL WORKFLOW NOTE:
The original ESM files are already ~87% translated to Portuguese.
The apply_translations.py script looks for English text in ESM and tries to match
against English keys in the translation file, but finds no matches because ESM
already has Portuguese text.

THIS FIXED VERSION:
1. Reads English text from ESM (the few untranslated English entries)
2. Looks up English text as keys in translation file
3. Replaces with Portuguese values
4. If already Portuguese, keeps as-is (identity mapping)
"""

import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import esm_roundtrip

print("APPLYING TRANSLATIONS (FIXED VERSION)")

BASE = r"C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files"
TRANS_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_TRANS = os.path.join(TRANS_DIR, "translations", "all_translations.json")

RECORD_FIELDS = {
    b"CELL": [b"NAME"],
    b"INFO": [b"NAME", b"BNAM"],
    b"CLAS": [b"NAME", b"FNAM", b"DESC"],
    b"SPEL": [b"FNAM", b"NAME"],
    b"FACT": [b"FNAM"],
}

def load_translations():
    with open(MASTER_TRANS, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Loaded {len(data)} categories, {sum(len(v) for v in data.values() if isinstance(v, dict)):,} entries")
    return data

def get_translation(translations, rec_type, field, text):
    key = f"{rec_type.decode('utf-8', errors='replace')}/{field.decode('utf-8', errors='replace')}"
    if key in translations:
        trans_dict = translations[key]
        if isinstance(trans_dict, dict):
            return trans_dict.get(text, text)
    return text

def apply_to_items(items, translations, rec_type, fields, stats):
    for it in items:
        if isinstance(it, esm_roundtrip.Group):
            apply_to_items(it.children, translations, rec_type, fields, stats)
            continue
        if it.type == rec_type:
            for sn, val in it.subs:
                if sn in fields and isinstance(val, bytes) and val:
                    try:
                        has_null = val.endswith(b"\x00")
                        text = val[:-1].decode("cp1252", errors="replace") if has_null else val.decode("cp1252", errors="replace")
                        text = text.rstrip("\x00")
                        if not text or text == "\x00":
                            continue
                        trans = get_translation(translations, rec_type, sn, text)
                        if trans != text:
                            new_val = trans.encode("cp1252", errors="replace")
                            if has_null or len(new_val) < len(val):
                                new_val += b"\x00"
                            idx = it.subs.index((sn, val))
                            it.subs[idx] = (sn, new_val)
                            stats["changed"] += 1
                        stats["total"] += 1
                    except Exception as e:
                        stats["errors"] += 1

def process_file(fn, translations):
    path = os.path.join(BASE, fn)
    if not os.path.exists(path):
        print(f"SKIP: {fn} not found")
        return {"total": 0, "changed": 0, "errors": 0}
    
    bak_path = path + ".bak"
    if not os.path.exists(bak_path):
        shutil.copy2(path, bak_path)
        print(f"Backup: {bak_path}")
    
    print(f"Processing {fn}...")
    with open(path, "rb") as f:
        data = f.read()
    items, pos = esm_roundtrip.parse(data)
    stats = {"total": 0, "changed": 0, "errors": 0}
    for rec_type, fields in RECORD_FIELDS.items():
        apply_to_items(items, translations, rec_type, fields, stats)
    new_data = esm_roundtrip.serialize(items)
    with open(path, "wb") as f:
        f.write(new_data)
    print(f"{fn}: {stats['changed']}/{stats['total']} translated, {stats['errors']} errors")
    return stats

def main():
    translations = load_translations()
    if not translations:
        print("ERROR: No translations loaded")
        return
    overall = {"total": 0, "changed": 0, "errors": 0}
    for fn in ["Morrowind.esm", "Tribunal.esm", "Bloodmoon.esm"]:
        stats = process_file(fn, translations)
        overall["total"] += stats["total"]
        overall["changed"] += stats["changed"]
        overall["errors"] += stats["errors"]
    print(f"Total: {overall['total']} processed, {overall['changed']} translated, {overall['errors']} errors")

if __name__ == "__main__":
    main()
