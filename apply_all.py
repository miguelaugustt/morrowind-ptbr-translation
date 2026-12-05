# -*- coding: utf-8 -*-
"""
Apply all translations to Morrowind ESM files.
Uses esm_roundtrip.py for lossless parsing/serialization.
"""
import sys, json, os, shutil
sys.path.insert(0, r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr')
from esm_roundtrip import parse, serialize

BASE = r'C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files'
FILES = ['Morrowind.esm', 'Tribunal.esm', 'Bloodmoon.esm']
TRANS_DIR = r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr\translations'
MASTER_TRANS = os.path.join(TRANS_DIR, 'all_translations.json')

# All translatable record types and their fields
RECORD_FIELDS = {
    b'CELL': [b'NAME'],
    b'INFO': [b'NAME', b'BNAM'],
    b'CLAS': [b'NAME', b'FNAM', b'DESC'],
    b'RACE': [b'NAME', b'FNAM', b'DESC'],
    b'BSGN': [b'NAME', b'FNAM', b'DESC'],
    b'SKIL': [b'DESC'],
    b'BOOK': [b'TEXT', b'FNAM', b'NAME'],
    b'SPEL': [b'FNAM', b'NAME'],
    b'ENCH': [b'FNAM', b'NAME'],
    b'WEAP': [b'FNAM', b'NAME'],
    b'ARMO': [b'FNAM', b'NAME'],
    b'CLOT': [b'FNAM', b'NAME'],
    b'MISC': [b'FNAM', b'NAME'],
    b'ALCH': [b'FNAM', b'NAME'],
    b'INGR': [b'FNAM', b'NAME'],
    b'NPC_': [b'FNAM', b'NAME'],
    b'CREA': [b'FNAM', b'NAME'],
    b'FACT': [b'FNAM', b'NAME'],
    b'DOOR': [b'FNAM'],
    b'ACTI': [b'FNAM'],
    b'CONT': [b'FNAM'],
    b'LIGH': [b'FNAM'],
    b'REGN': [b'FNAM', b'NAME'],
    b'GMST': [b'NAME'],
    b'PROB': [b'FNAM'],
    b'REPA': [b'FNAM'],
    b'LOCK': [b'FNAM'],
}

def load_translations():
    """Load all translations from master file."""
    with open(MASTER_TRANS, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_translation(translations, rec_type, field, text):
    """Get translated text if available."""
    key = f"{rec_type.decode()}/{field.decode()}"
    return translations.get(key, {}).get(text, text)

def apply_to_items(items, translations, rec_type, fields, stats):
    """Apply translations to items of a specific type."""
    for it in items:
        if it.type == b'GRUP':
            apply_to_items(it.children, translations, rec_type, fields, stats)
            continue
        
        if it.type == rec_type:
            for sn, val in it.subs:
                if sn in fields and val:
                    try:
                        # Handle null-terminated strings
                        has_null = val.endswith(b'\x00')
                        text = val[:-1].decode('cp1252', errors='strict') if has_null else val.decode('cp1252', errors='strict')
                        
                        trans = get_translation(translations, rec_type, sn, text)
                        
                        if trans != text:
                            # Encode back to cp1252
                            new_val = trans.encode('cp1252', errors='strict')
                            if has_null:
                                new_val += b'\x00'
                            # Update in place
                            idx = it.subs.index((sn, val))
                            it.subs[idx] = (sn, new_val)
                            stats['changed'] += 1
                        stats['total'] += 1
                    except UnicodeDecodeError:
                        pass

def process_file(fn, translations, backup=True):
    """Process a single ESM file."""
    path = os.path.join(BASE, fn)
    
    if backup:
        bak_path = path + '.bak'
        if not os.path.exists(bak_path):
            shutil.copy2(path, bak_path)
            print(f"  Backup: {bak_path}")
    
    print(f"Processing {fn}...")
    data = open(path, 'rb').read()
    items, pos = parse(data)
    
    stats = {'total': 0, 'changed': 0}
    
    for rec_type, fields in RECORD_FIELDS.items():
        apply_to_items(items, translations, rec_type, fields, stats)
    
    # Serialize and write
    new_data = serialize(items)
    with open(path, 'wb') as f:
        f.write(new_data)
    
    print(f"  {fn}: {stats['changed']}/{stats['total']} texts translated")
    return stats

def main():
    print("Loading translations...")
    translations = load_translations()
    total_keys = sum(len(v) for v in translations.values())
    print(f"Loaded {total_keys} translations across {len(translations)} categories")
    
    overall = {'total': 0, 'changed': 0}
    
    for fn in FILES:
        stats = process_file(fn, translations)
        overall['total'] += stats['total']
        overall['changed'] += stats['changed']
    
    print(f"\n=== DONE ===")
    print(f"Total texts processed: {overall['total']}")
    print(f"Total texts translated: {overall['changed']}")
    print(f"Backups saved as *.bak")

if __name__ == '__main__':
    main()