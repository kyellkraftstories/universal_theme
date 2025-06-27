# Dynamic Sub-Navigation Setup Guide

This guide explains how to set up the metaobjects needed for the dynamic sub-navigation system.

## Step 1: Create Navigation Item Metaobject

In Shopify Admin → Settings → Metaobjects:

### Create "Navigation Item" Definition
```json
{
  "name": "Navigation Item",
  "type": "navigation_item",
  "fields": [
    {
      "key": "title",
      "name": "Title",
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
      "key": "order",
      "name": "Display Order",
      "type": "number_integer",
      "required": false,
      "description": "Controls the order of items (lower numbers appear first)"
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
      "name": "Group Name",
      "type": "single_line_text", 
      "required": true
    },
    {
      "key": "primary_items",
      "name": "Primary Navigation Items",
      "type": "list.metaobject_reference",
      "metaobject": "navigation_item",
      "required": false
    },
    {
      "key": "secondary_items", 
      "name": "Secondary Navigation Items",
      "type": "list.metaobject_reference",
      "metaobject": "navigation_item", 
      "required": false
    },
    {
      "key": "description",
      "name": "Description",
      "type": "multi_line_text",
      "required": false
    }
  ]
}
```

## Step 3: Create Your Navigation Items

Create individual navigation items:

### Example Primary Items:
- **Home** (title: "Home", url: "/", icon: home-icon.png, order: 1)
- **Workshops** (title: "Workshops", url: "/collections/workshops", icon: workshop-icon.png, order: 2)
- **About** (title: "About", url: "/pages/about", icon: about-icon.png, order: 3)
- **Contact** (title: "Contact", url: "/pages/contact", icon: contact-icon.png, order: 4)

### Example Secondary Items:
- **Virtual Events** (title: "Virtual Events", url: "/collections/virtual")
- **In-Person Classes** (title: "In-Person", url: "/collections/in-person")
- **Corporate Events** (title: "Corporate", url: "/collections/corporate")

## Step 4: Create Navigation Groups

Create navigation groups and assign your items:

### Main Navigation Group
- **Group Name**: "Main Site Navigation"
- **Primary Items**: Select your main navigation items
- **Secondary Items**: Select your secondary navigation items

### Workshop Navigation Group  
- **Group Name**: "Workshop Navigation"
- **Primary Items**: Workshop-specific navigation
- **Secondary Items**: Workshop categories

## Step 5: Use in Templates

### In your page templates:
1. Add the "Dynamic Sub Navigation" section
2. Select your navigation group 
3. Set the active item handle (optional)

### Example Usage:
```json
{
  "sections": {
    "sub_nav": {
      "type": "Sub-nav",
      "settings": {
        "navigation_group": "gid://shopify/Metaobject/12345678",
        "active_item": "workshops",
        "show_secondary_nav": true
      }
    }
  }
}
```

## Benefits

✅ **Reusable**: Same navigation can be used across multiple pages
✅ **Dynamic**: Easy to add/remove/reorder items without code changes  
✅ **Flexible**: Different navigation groups for different sections
✅ **Active State**: Control which item is highlighted per page
✅ **Icons**: Visual icons for better UX
✅ **Responsive**: Mobile-optimized design

## Active Item Examples

Set the `active_item` handle to match your navigation item handles:
- "home" - highlights Home
- "workshops" - highlights Workshops  
- "about" - highlights About
- etc.

The system will also auto-detect active items based on current URL matching. 