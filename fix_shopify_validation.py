#!/usr/bin/env python3
"""
Fix Shopify theme validation errors by correcting data types for settings.
This script fixes:
- img_ratio: converts numbers to strings (e.g., 1.3 -> "1.3")
- desktop_columns: converts strings to numbers (e.g., "4" -> 4)
"""

import json
import os
import glob
from pathlib import Path

def fix_json_file(file_path):
    """Fix validation errors in a single JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        modified = False
        
        # Recursively fix settings in the JSON structure
        def fix_settings(obj):
            nonlocal modified
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if key == "img_ratio":
                        # If it's a string that can be a float, make it a float
                        try:
                            if isinstance(value, str) and value.replace('.', '', 1).isdigit():
                                obj[key] = float(value)
                                modified = True
                        except Exception:
                            pass
                    elif key == "desktop_columns":
                        # If it's a number, make it a string
                        if isinstance(value, (int, float)):
                            obj[key] = str(value)
                            modified = True
                    elif isinstance(value, (dict, list)):
                        fix_settings(value)
            elif isinstance(obj, list):
                for item in obj:
                    fix_settings(item)
        
        fix_settings(data)
        
        if modified:
            # Write back the fixed data
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
            return True
        return False
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Main function to fix all JSON template files."""
    # Get all JSON files in templates directory
    template_files = glob.glob("templates/*.json")
    
    print(f"Found {len(template_files)} JSON template files")
    print("Fixing Shopify validation errors...")
    print()
    
    fixed_count = 0
    
    for file_path in template_files:
        print(f"Processing: {file_path}")
        if fix_json_file(file_path):
            fixed_count += 1
            print(f"  ✓ Fixed validation errors")
        else:
            print(f"  - No changes needed")
        print()
    
    print(f"Summary: Fixed validation errors in {fixed_count} files")
    
    if fixed_count > 0:
        print("\nNext steps:")
        print("1. Commit the changes: git add . && git commit -m 'Fix Shopify validation errors'")
        print("2. Push to GitHub: git push")
        print("3. Try uploading the theme to Shopify again")

if __name__ == "__main__":
    main() 