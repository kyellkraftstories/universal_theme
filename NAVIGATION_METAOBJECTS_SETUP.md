# Simple Sub-Navigation Setup Guide

This guide explains how to set up the simple navigation metaobjects for your dynamic sub-navigation.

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
      "key": "active",
      "name": "Active",
      "type": "boolean",
      "required": false,
      "description": "Check this to highlight this item as active"
    }
  ]
}
```

## Step 2: Create Your Navigation Items

Go to Content → Metaobjects → Navigation Items and create your menu items:

### Example Items:
- **Home**
  - Name: `Home`
  - URL: `/`
  - Icon: Upload home icon
  - Active: Check this on your homepage

- **Workshops**
  - Name: `Workshops`
  - URL: `/collections/workshops`
  - Icon: Upload workshop icon
  - Active: Check this on workshop pages

- **About**
  - Name: `About`
  - URL: `/pages/about`
  - Icon: Upload about icon
  - Active: Check this on about page

- **Contact**
  - Name: `Contact`
  - URL: `/pages/contact`
  - Icon: Upload contact icon
  - Active: Check this on contact page

## Step 3: Use in Templates

### In your page templates:
1. Add the "Simple Sub Navigation" section
2. Select your navigation items
3. The active item will be highlighted based on the "Active" checkbox

### Example Usage:
```json
{
  "sections": {
    "sub_nav": {
      "type": "Sub-nav",
      "settings": {
        "navigation_items": [
          "gid://shopify/Metaobject/12345678",
          "gid://shopify/Metaobject/12345679",
          "gid://shopify/Metaobject/12345680"
        ]
      }
    }
  }
}
```

## Benefits

✅ **Super Simple**: Just 4 fields per navigation item
✅ **Reusable**: Same navigation items across multiple pages
✅ **Visual**: Upload custom icons for each item
✅ **Active Control**: Check/uncheck which item is highlighted
✅ **Responsive**: Mobile-optimized design
✅ **Clean**: No complex hover menus - just a simple, clean navigation bar

## Pro Tips

- **Icons**: Use 44x44px square icons for best results
- **Active State**: Only check "Active" on one item per page
- **URLs**: Use full URLs starting with `/` for internal links
- **Order**: Items appear in the order you select them in the section settings

That's it! Much simpler than before. 🎉 