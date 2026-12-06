#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Git setup and upload script for GitHub release.
This script prepares everything for git commands.
"""

import os
import subprocess
import sys

# Change to project directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("GITHUB SETUP SCRIPT")
print("=" * 60)

# Create .gitignore
gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
*.egg-info/
dist/
build/

# OS files
.DS_Store
Thumbs.db

# Backup Files
*.bak

# Large files (keep in releases)
translations/all_translations.json

# Release ZIP (will be created)
*.zip
"""

with open('.gitignore', 'w', encoding='utf-8') as f:
    f.write(gitignore_content)
print("[1] Created .gitignore")

# Files to add
files_to_add = [
    # Release package
    'morrowind_ptbr_translation.zip',
    
    # Documentation
    'README.md',
    'TRANSLATION_COMPLETE.md',
    'DIAGNOSIS_REPORT.md',
    'translation_status.txt',
    
    # Tools
    'apply_translations_fixed.py',
    'final_verification.py',
    'check_openmw_ready.py',
    'FINALIZE_PROJECT.py',
    'create_github_release.py',
    'git_upload.py',
    'git_setup.py',
    'SHOW_ME_GITHUB_SUMMARY.py',
    'SUMMARY_FOR_GITHUB.md',
]

print(f"\n[2] Files to add: {len(files_to_add)}")
for f in files_to_add:
    if os.path.exists(f):
        print(f"    [OK] {f}")
    else:
        print(f"    [MISSING] {f}")

# Add everything
print("\n[3] Adding files...")
for f in files_to_add:
    if os.path.exists(f):
        subprocess.run(['git', 'add', f], capture_output=True)

subprocess.run(['git', 'add', '.gitignore'], capture_output=True)

# Check status
print("\n[4] Git status:")
result = subprocess.run(['git', 'status', '--short'], capture_output=True, text=True)
if result.stdout.strip():
    for line in result.stdout.split('\n')[:20]:  # Show first 20 lines
        print(f"  {line}")
    if '\n' in result.stdout:
        lines = result.stdout.split('\n')
        if len(lines) > 20:
            print(f"  ... and {len(lines) - 20} more")
else:
    print("  No changes")

print("")
print("=" * 60)
print("NEXT STEPS")
print("=" * 60)

print("""
1. CONFIGURE REMOTE (if needed):
   git remote add origin <YOUR_GITHUB_REPO_URL>
   
   Example:
   git remote add origin https://github.com/yourusername/morrowind-ptbr-translation.git

2. COMMIT:
   git commit -m "Release v1.0.0 - Morrowind PT-BR translation complete"

3. PUSH:
   git push -u origin main

4. CREATE GITHUB RELEASE:
   - Go to your repository on GitHub
   - Releases -> Draft new release
   - Tag: v1.0.0
   - Title: Morrowind PT-BR Translation v1.0.0
   - Description: Copy from GITHUB_RELEASE_DESCRIPTION.md
   - Attach moveoverin_ptbr_translation.zip
   - Publish!

Done!
""")