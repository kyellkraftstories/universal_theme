#!/usr/bin/env python3
"""
Fix Shopify theme validation errors by correcting data types for settings based on section types.
This script intelligently determines the correct data type based on the section schema.
"""

import json
import os
import glob
from pathlib import Path

# Define which sections expect which data types for specific settings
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
        "img_ratio": "string"
    },
    # Collection sections expect desktop_columns as number
    "collection": {
        "desktop_columns": "number"
    }
}

def get_section_type_from_settings(settings):
    """Determine section type from settings structure."""
    # Check for specific section identifiers
    if "blog" in settings and "img_ratio" in settings:
        return "blog-post"
    elif "collection" in settings and "desktop_columns" in settings:
        return "collection"
    elif "search" in settings:
        return "search"
    elif "product-recommendations" in settings:
        return "product-recommendations"
    elif "images-with-text" in settings or "image_layout" in settings:
        return "images-with-text"
    elif "collection_list" in settings:
        return "collection-list"
    elif "multiple-collections" in settings:
        return "multiple-collections"
    return None

def fix_json_file(file_path):
    """Fix validation errors in a single JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        modified = False
        
        # Recursively fix settings in the JSON structure
        def fix_settings(obj, section_type=None):
            nonlocal modified
            if isinstance(obj, dict):
                # Try to determine section type from the current object
                if section_type is None and "type" in obj:
                    section_type = obj["type"]
                
                for key, value in obj.items():
                    if key == "settings" and isinstance(value, dict):
                        # This is a settings object, apply fixes based on section type
                        fix_settings(value, section_type)
                    elif key == "img_ratio":
                        if section_type in SECTION_SETTING_TYPES and SECTION_SETTING_TYPES[section_type].get("img_ratio") == "number":
                            # Should be a number
                            if isinstance(value, str):
                                try:
                                    obj[key] = float(value)
                                    modified = True
                                    print(f"  Fixed img_ratio: '{value}' -> {float(value)} (number)")
                                except ValueError:
                                    pass
                        elif section_type in SECTION_SETTING_TYPES and SECTION_SETTING_TYPES[section_type].get("img_ratio") == "string":
                            # Should be a string
                            if isinstance(value, (int, float)):
                                obj[key] = str(value)
                                modified = True
                                print(f"  Fixed img_ratio: {value} -> '{value}' (string)")
                    elif key == "desktop_columns":
                        if section_type in SECTION_SETTING_TYPES and SECTION_SETTING_TYPES[section_type].get("desktop_columns") == "number":
                            # Should be a number
                            if isinstance(value, str) and value.isdigit():
                                obj[key] = int(value)
                                modified = True
                                print(f"  Fixed desktop_columns: '{value}' -> {int(value)} (number)")
                        elif section_type in SECTION_SETTING_TYPES and SECTION_SETTING_TYPES[section_type].get("desktop_columns") == "string":
                            # Should be a string
                            if isinstance(value, (int, float)):
                                obj[key] = str(value)
                                modified = True
                                print(f"  Fixed desktop_columns: {value} -> '{value}' (string)")
                    elif isinstance(value, (dict, list)):
                        fix_settings(value, section_type)
            elif isinstance(obj, list):
                for item in obj:
                    fix_settings(item, section_type)
        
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
    print("Fixing Shopify validation errors with intelligent type detection...")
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
        print("1. Commit the changes: git add . && git commit -m 'Fix Shopify validation errors with intelligent type detection'")
        print("2. Push to GitHub: git push")
        print("3. Try uploading the theme to Shopify again")

if __name__ == "__main__":
    main() 