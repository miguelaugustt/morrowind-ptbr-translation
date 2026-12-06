#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Automated Git upload script for GitHub release.
Requires git to be configured and remote repository set up.
"""

import os
import subprocess
import sys

# Change to project directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("GITHUB UPLOAD SCRIPT")
print("=" * 60)

# Check git status
print("\n[1] Checking git status...")
result = subprocess.run(['git', 'status'], capture_output=True, text=True)
if result.returncode != 0:
    print("ERROR: Not a git repository or git not configured")
    print(result.stderr)
    sys.exit(1)

print("Git repository found!")

# Check remote
print("\n[2] Checking remote origin...")
result = subprocess.run(['git', 'remote', '-v'], capture_output=True, text=True)
if result.stdout.strip():
    print(result.stdout)
else:
    print("WARNING: No remote origin configured!")
    print("Run: git remote add origin <YOUR_GITHUB_REPO_URL>")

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
    'SHOW_ME_GITHUB_SUMMARY.py',
    'SUMMARY_FOR_GITHUB.md',
]

print(f"\n[3] Files to add: {len(files_to_add)}")
for f in files_to_add:
    if os.path.exists(f):
        print(f"    [OK] {f}")
    else:
        print(f"    [MISSING] {f}")

# Add files
print("\n[4] Adding files to git...")
for f in files_to_add:
    if os.path.exists(f):
        result = subprocess.run(['git', 'add', f], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"    Added: {f}")
        else:
            print(f"    Error: {f} - {result.stderr}")

# Check status
print("\n[5] Git status after adding...")
result = subprocess.run(['git', 'status', '--short'], capture_output=True, text=True)
if result.stdout.strip():
    print(result.stdout)
else:
    print("No changes to commit")
    sys.exit(0)

print("\n" + "=" * 60)
print("READY TO COMMIT")
print("=" * 60)
print("""
Run these commands in your terminal:

    git commit -m "Release v1.0.0 - Morrowind PT-BR translation complete"
    git push origin main

After committing, create the GitHub Release:
1. Go to GitHub > Releases > Draft new release
2. Tag: v1.0.0
3. Title: Morrowind PT-BR Translation v1.0.0
4. Description: Use content from GITHUB_RELEASE_DESCRIPTION.md
5. Attach: moveoverin_ptbr_translation.zip
6. Publish!
""")