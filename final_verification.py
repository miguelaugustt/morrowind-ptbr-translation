#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Final verification of all translation fixes.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

TRANS_DIR = os.path.dirname(os.path.abspath(__file__))
MASTER_TRANS = os.path.join(TRANS_DIR, "translations", "all_translations.json")

print("FINAL VERIFICATION OF ALL TRANSLATIONS")
print("=" * 60)

with open(MASTER_TRANS, "r", encoding="utf-8") as f:
    translations = json.load(f)

total = sum(len(v) for v in translations.values() if isinstance(v, dict))
print(f"Total translation entries: {total}")

# Check key translations
key_checks = [
    ("SPEL/NAME", "hand of sleep", "mão de sono"),
    ("SPEL/NAME", "hand of decay", "mão de decadência"),
    ("CLAS/NAME", "Ordinator Guard", "Guarda Ordinator"),
    ("SOUN/NAME", "Light Armor Hit", "Golpe de Armadura Leve"),
    ("SOUN/NAME", "Heavy Armor Hit", "Golpe de Armadura Pesada"),
    ("FACT/NAME", "Census and Excise", "Censura e Excisão"),
]

print("Key translations:")
all_pass = True
for category, english, expected in key_checks:
    if category in translations and english in translations[category]:
        actual = translations[category][english]
        if actual == expected:
            print(f"  PASS [{category}] {english}")
        else:
            print(f"  FAIL [{category}] {english}: expected {expected}, got {actual}")
            all_pass = False
    else:
        print(f"  FAIL [{category}] {english}: MISSING")
        all_pass = False

if all_pass:
    print("\nALL CHECKS PASSED - Translation database is ready!")
else:
    print("\nSome issues found - see details above")
