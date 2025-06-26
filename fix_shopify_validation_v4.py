#!/usr/bin/env python3
"""
Fix Shopify theme validation errors by correcting data types for settings based on section types.
This script uses the correct data types based on actual section schema definitions.
"""

import json
import os
import glob
from pathlib import Path

# Define which sections expect which data types for specific settings
# Based on actual section schema definitions
SECTION_SETTING_TYPES = {
    # Sections that expect img_ratio as a number (range type)
    "blog-post": {
        "img_ratio": "number"
    },
    # Sections that expect img_ratio as a string (select type)
    "images-with-text": {
        "img_ratio": "string"
    },
    "search": {
        "img_ratio": "string",
        "desktop_columns": "number"
    },
    "product-recommendations": {
        "img_ratio": "string"
    },
    "collection-list": {
        "img_ratio": "string",
        "desktop_columns": "number"
    },
    "multiple-collections": {
        "img_ratio": "string",
        "desktop_columns": "string"  # This section expects string
    },
    # Products section expects desktop_columns as string (select type)
    "products": {
        "img_ratio": "string",
        "desktop_columns": "string"
    },
    # Featured-collection section expects desktop_columns as number (range type)
    "featured-collection": {
        "img_ratio": "string",
        "desktop_columns": "number"
    },
    # Blog-posts section expects desktop_columns as string (select type)
    "blog-posts": {
        "img_ratio": "number",
        "desktop_columns": "string"
    },
    # Multicolumn section expects desktop_columns as number (range type)
    "multicolumn": {
        "desktop_columns": "number"
    }
}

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
                # Check if this is a section object
                if "type" in obj and "settings" in obj:
                    section_type = obj["type"]
                    settings = obj["settings"]
                    
                    # Apply fixes based on section type
                    if section_type in SECTION_SETTING_TYPES:
                        section_rules = SECTION_SETTING_TYPES[section_type]
                        
                        for setting_name, expected_type in section_rules.items():
                            if setting_name in settings:
                                current_value = settings[setting_name]
                                
                                if expected_type == "number":
                                    # Should be a number
                                    if isinstance(current_value, str):
                                        try:
                                            if "." in current_value:
                                                settings[setting_name] = float(current_value)
                                            else:
                                                settings[setting_name] = int(current_value)
                                            modified = True
                                            print(f"  Fixed {setting_name}: '{current_value}' -> {settings[setting_name]} (number)")
                                        except ValueError:
                                            pass
                                elif expected_type == "string":
                                    # Should be a string
                                    if isinstance(current_value, (int, float)):
                                        settings[setting_name] = str(current_value)
                                        modified = True
                                        print(f"  Fixed {setting_name}: {current_value} -> '{settings[setting_name]}' (string)")
                
                # Continue recursion for nested objects
                for key, value in obj.items():
                    if isinstance(value, (dict, list)):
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
    print("Fixing Shopify validation errors with correct section type mappings...")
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
        print("1. Commit the changes: git add . && git commit -m 'Fix Shopify validation errors with correct section type mappings'")
        print("2. Push to GitHub: git push")
        print("3. Try uploading the theme to Shopify again")

if __name__ == "__main__":
    main() 