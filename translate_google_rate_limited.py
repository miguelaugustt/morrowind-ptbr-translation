# -*- coding: utf-8 -*-
"""
Translate Morrowind texts using Google Translate with proper rate limiting.
Install: pip install deep-translator
"""
import sys, json, os, time, re
sys.path.insert(0, r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr')
from esm_roundtrip import parse

try:
    from deep_translator import GoogleTranslator
    HAS_TRANSLATOR = True
except ImportError:
    HAS_TRANSLATOR = False
    print("Install deep-translator: pip install deep-translator")

BASE = r'C:\Program Files (x86)\Steam\steamapps\common\Morrowind\Data Files'
FILES = ['Morrowind.esm', 'Tribunal.esm', 'Bloodmoon.esm']
OUT_DIR = r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr\translations'

# Priority order - translate most important first
PRIORITY_TYPES = [
    (b'INFO', [b'NAME']),      # Dialogue text - HIGHEST PRIORITY
    (b'CLAS', [b'NAME', b'FNAM', b'DESC']),  # Classes
    (b'RACE', [b'NAME', b'FNAM', b'DESC']),  # Races
    (b'BSGN', [b'NAME', b'FNAM', b'DESC']),  # Birthsigns
    (b'SKIL', [b'DESC']),       # Skills
    (b'BOOK', [b'TEXT', b'FNAM', b'NAME']),  # Books (content first!)
    (b'SPEL', [b'FNAM', b'NAME']),  # Spells
    (b'ENCH', [b'FNAM', b'NAME']),  # Enchantments
    (b'WEAP', [b'FNAM', b'NAME']),
    (b'ARMO', [b'FNAM', b'NAME']),
    (b'CLOT', [b'FNAM', b'NAME']),
    (b'MISC', [b'FNAM', b'NAME']),
    (b'ALCH', [b'FNAM', b'NAME']),
    (b'INGR', [b'FNAM', b'NAME']),
    (b'NPC_', [b'FNAM', b'NAME']),
    (b'CREA', [b'FNAM', b'NAME']),
    (b'FACT', [b'FNAM', b'NAME']),
    (b'DOOR', [b'FNAM']),
    (b'ACTI', [b'FNAM']),
    (b'CONT', [b'FNAM']),
    (b'LIGH', [b'FNAM']),
    (b'REGN', [b'FNAM', b'NAME']),
    (b'GMST', [b'NAME']),       # Month names, etc.
    (b'CELL', [b'NAME']),       # Cells (already done)
]

# Texts that should NOT be translated
SKIP_PATTERNS = [
    r'^[0-9]+$',           # Pure numbers
    r'^[A-Fa-f0-9]{8,}$',  # Hex codes
    r'^[a-z_]+_[0-9]+$',   # IDs like "misc_com_bottle_01"
    r'^[A-Z]{2,}_',        # Prefix codes
    r'\\\\',               # File paths
    r'\.tga$',             # Texture files
    r'\.wav$',             # Sound files
    r'\.mp3$',             # Sound files
    r'^0x',                # Hex
    r'^\\',                # Escape sequences
    r'^[A-Z0-9_]{20,}$',   # Long codes
]

def should_skip(text):
    """Check if text should not be translated."""
    if not text or len(text.strip()) < 2:
        return True
    for pattern in SKIP_PATTERNS:
        if re.search(pattern, text):
            return True
    # Skip if mostly numbers/symbols
    alpha = sum(1 for c in text if c.isalpha())
    if alpha < len(text) * 0.3:
        return True
    return False

def load_existing_translations():
    """Load all existing translations from JSON files."""
    translations = {}
    
    # Load individual files
    for fname in os.listdir(OUT_DIR):
        if fname.startswith('trans_') and fname.endswith('.json'):
            key = fname[6:-5].replace('_', '/')
            path = os.path.join(OUT_DIR, fname)
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    translations[key] = json.load(f)
            except:
                pass
    
    # Cell translations
    cell_path = r'C:\Users\Pichau\AppData\Local\Temp\opencode\morrowind_tr\cell_translations.json'
    if os.path.exists(cell_path):
        with open(cell_path, 'r', encoding='utf-8') as f:
            translations['CELL/NAME'] = json.load(f)
    
    return translations

def extract_texts_for_type(items, rec_type, fields):
    """Extract texts for a specific record type and fields."""
    texts = set()
    
    def process(items):
        for it in items:
            if it.type == b'GRUP':
                process(it.children)
                continue
            if it.type == rec_type:
                for sn, val in it.subs:
                    if sn in fields and val:
                        try:
                            if val.endswith(b'\x00'):
                                text = val[:-1].decode('cp1252', errors='strict')
                            else:
                                text = val.decode('cp1252', errors='strict')
                            if text and not should_skip(text):
                                texts.add(text)
                        except UnicodeDecodeError:
                            pass
    
    process(items)
    return texts

def translate_with_retry(translator, text, max_retries=3):
    """Translate single text with retries and exponential backoff."""
    for attempt in range(max_retries):
        try:
            result = translator.translate(text)
            return result
        except Exception as e:
            if attempt < max_retries - 1:
                wait = (2 ** attempt) * 2  # 2s, 4s, 8s
                print(f"    Retry {attempt+1}/{max_retries} after {wait}s: {e}")
                time.sleep(wait)
            else:
                raise
    return text

def translate_batch_safe(texts, translator, batch_size=20):
    """Translate batch with proper rate limiting (5 req/sec = 0.2s between)."""
    results = {}
    texts_list = list(texts)
    delimiter = "|||DELIM|||"
    
    for i in range(0, len(texts_list), batch_size):
        batch = texts_list[i:i+batch_size]
        combined = delimiter.join(batch)
        
        try:
            translated = translate_with_retry(translator, combined)
            parts = translated.split(delimiter)
            
            for orig, trans in zip(batch, parts):
                trans = trans.strip()
                if trans and trans != orig:
                    results[orig] = trans
                else:
                    results[orig] = orig
            
            # Rate limit: 5 req/sec = 0.2s between requests
            time.sleep(0.22)
            
        except Exception as e:
            print(f"  Batch failed: {e}")
            for orig in batch:
                results[orig] = orig
            time.sleep(2)  # Longer pause on error
    
    return results

def main():
    if not HAS_TRANSLATOR:
        print("Please install: pip install deep-translator")
        return
    
    translator = GoogleTranslator(source='en', target='pt')
    
    # Load existing translations for resume
    EXISTING = load_existing_translations()
    print(f"Loaded existing translations for {len(EXISTING)} categories")
    
    # Load all ESM data once
    print("Loading ESM files...")
    all_items = {}
    for fn in FILES:
        path = os.path.join(BASE, fn)
        data = open(path, 'rb').read()
        items, pos = parse(data)
        all_items[fn] = items
    
    # Process each priority type
    for rec_type, fields in PRIORITY_TYPES:
        for field in fields:
            key = f"{rec_type.decode()}/{field.decode()}"
            safe_key = key.replace('/', '_')
            
            existing = EXISTING.get(key, {})
            
            print(f"\n=== Processing {key} ===")
            
            # Extract texts from all files
            all_texts = set()
            for fn, items in all_items.items():
                texts = extract_texts_for_type(items, rec_type, [field])
                all_texts.update(texts)
            
            print(f"  Found {len(all_texts)} unique texts")
            
            # Filter out already translated
            to_translate = [t for t in all_texts if t not in existing]
            print(f"  Need to translate: {len(to_translate)}")
            
            if not to_translate:
                print("  Already complete!")
                continue
            
            # Translate in batches
            print("  Translating...")
            new_translations = translate_batch_safe(to_translate, translator)
            
            # Merge with existing
            if key not in EXISTING:
                EXISTING[key] = {}
            EXISTING[key].update(new_translations)
            
            # Save individual file
            path = os.path.join(OUT_DIR, f'trans_{safe_key}.json')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(EXISTING[key], f, ensure_ascii=False, indent=2)
            
            # Save master
            master_path = os.path.join(OUT_DIR, 'all_translations.json')
            with open(master_path, 'w', encoding='utf-8') as f:
                json.dump(EXISTING, f, ensure_ascii=False, indent=2)
            
            print(f"  Saved {len(new_translations)} new translations")
            
            # Small delay between field types
            time.sleep(0.5)

if __name__ == '__main__':
    main()