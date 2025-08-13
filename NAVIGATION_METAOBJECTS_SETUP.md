# Location Sub-Navigation Setup Guide

This guide explains how to set up location-based navigation menus like "Virtual / Honolulu / New York".

## Step 1: Create Navigation Item Metaobject

In Shopify Admin → Settings → Metaobjects:

### Create "Navigation Item" Definition
```json
{
  "name": "Navigation Item",
  "type": "navigation_item",
  "fields": [
    {
      "key": "name",
      "name": "Name",
      "type": "single_line_text",
      "required": true
    },
    {
      "key": "url", 
      "name": "URL",
      "type": "url",
      "required": true
    },
    {
      "key": "icon",
      "name": "Icon",
      "type": "file_reference",
      "required": false,
      "description": "Upload a square icon (44x44px recommended)"
    },
    {
      "key": "open_in_new_tab",
      "name": "Open in New Tab",
      "type": "boolean",
      "required": false,
      "description": "Check this to open the link in a new tab/window"
    }
  ]
}
```

## Step 2: Create Navigation Group Metaobject

### Create "Navigation Group" Definition
```json
{
  "name": "Navigation Group",
  "type": "navigation_group",
  "fields": [
    {
      "key": "name",
      "name": "Menu Name",
      "type": "single_line_text",
      "required": true
    },
    {
      "key": "navigation_items",
      "name": "Navigation Items",
      "type": "list.metaobject_reference",
      "metaobject": "navigation_item",
      "required": false
    }
  ]
}
```

## Step 3: Create Your Navigation Items

Go to Content → Metaobjects → Navigation Items and create your location items:

### Example Location Items:
- **Virtual**
  - Name: `Virtual`
  - URL: `/pages/virtual-classes` or `/collections/virtual`
  - Icon: Upload virtual/computer icon

- **Honolulu**
  - Name: `Honolulu`
  - URL: `/pages/honolulu-classes`
  - Icon: Upload Hawaii/palm tree icon

- **New York**
  - Name: `New York`
  - URL: `/pages/new-york-classes`
  - Icon: Upload NYC/building icon

## Step 4: Create Navigation Group

Go to Content → Metaobjects → Navigation Groups:

### Create "Classes Top Menu"
- **Menu Name**: `Classes Top Menu`
- **Navigation Items**: Select Virtual, Honolulu, New York (in that order)

## Step 5: Use in Templates

### Add to your Virtual, Honolulu, and New York page templates:
1. Edit each page template (e.g., `templates/page.virtual-classes.json`)
2. Add the "Location Sub Navigation" section
3. Select your "Classes Top Menu" navigation group

### Example Usage:
```json
{
  "sections": {
    "location_nav": {
      "type": "Sub-nav",
      "settings": {
        "navigation_group": "gid://shopify/Metaobject/12345678"
      }
    }
  },
  "order": ["location_nav", "...other sections..."]
}
```

## How It Works

✅ **Auto-Detection**: The current page will automatically be highlighted based on URL matching
✅ **Same Menu Everywhere**: Use the same "Classes Top Menu" on all three pages
✅ **Icons**: Each location gets its own custom icon
✅ **Clean Design**: Simple horizontal navigation with active state

### Example URLs and Auto-Detection:
- If you're on `/pages/virtual-classes` → "Virtual" will be highlighted
- If you're on `/pages/honolulu-classes` → "Honolulu" will be highlighted  
- If you're on `/pages/new-york-classes` → "New York" will be highlighted

## Pro Tips

- **URL Matching**: Make sure your page URLs contain unique identifiers (like "virtual", "honolulu", "new-york")
- **Icons**: Use 44x44px square icons for best results
- **Order**: Items appear in the order you select them in the navigation group
- **Reusable**: Create different navigation groups for different sections (e.g., "Workshop Types Menu", "Location Menu", etc.)
- **External Links**: Use the "Open in New Tab" option for external links or when you want users to stay on your site

## New Feature: Open Links in New Tab

✅ **New Tab Option**: Each navigation item now has an "Open in New Tab" checkbox
✅ **Visual Indicator**: Links that open in new tabs show a small external link icon
✅ **Security**: Uses `rel="noopener noreferrer"` for security when opening external links
✅ **Responsive**: Icon scales appropriately on mobile devices

### How to Use:
1. When editing a Navigation Item, check the "Open in New Tab" checkbox
2. The link will automatically open in a new tab/window
3. A small external link icon will appear next to the item name
4. Perfect for external links or when you want users to stay on your current page

Perfect for location-based navigation! 🌴🗽💻 