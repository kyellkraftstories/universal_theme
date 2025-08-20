# Tag Metaobject Setup Guide

## Overview
This guide explains how to set up the new **Tag** metaobject for dynamic, reusable tags with custom color themes.

## Tag Metaobject Structure

### Create New Metaobject: "Tag"

1. **Go to Shopify Admin → Content → Metaobjects**
2. **Click "Add definition"**
3. **Name:** `Tag`
4. **Type:** `tag`

### Fields to Add:

#### 1. Display Name (Required)
- **Field name:** `name`
- **Type:** Single line text
- **Description:** The text displayed on the tag
- **Examples:** "Air Travel Friendly", "Stay-Local Project", "Beginner Friendly", "Advanced Level"

#### 2. Icon (Optional)
- **Field name:** `icon`
- **Type:** Single line text
- **Description:** SVG icon code or icon identifier
- **Examples:** "airplane", "home", "star", "clock"

#### 3. Background Color (Required)
- **Field name:** `background_color`
- **Type:** Color
- **Description:** Background color for the tag
- **Examples:** Light blue (#eff6ff), Light gray (#f9fafb), Light green (#f0fdf4)

#### 4. Text Color (Required)
- **Field name:** `text_color`
- **Type:** Color
- **Description:** Text color for the tag
- **Examples:** Blue (#3b82f6), Gray (#6b7280), Green (#16a34a)

#### 5. Border Color (Required)
- **Field name:** `border_color`
- **Type:** Color
- **Description:** Border color for the tag
- **Examples:** Blue (#93c5fd), Gray (#d1d5db), Green (#86efac)

#### 6. Category (Optional)
- **Field name:** `category`
- **Type:** Single line text
- **Description:** Tag category for organization
- **Examples:** "travel", "difficulty", "duration", "requirements"

## Example Tags to Create

### 1. Air Travel Friendly
- **Name:** "Air Travel Friendly"
- **Icon:** "airplane"
- **Background Color:** #eff6ff (light blue)
- **Text Color:** #3b82f6 (blue)
- **Border Color:** #93c5fd (medium blue)
- **Category:** "travel"

### 2. Stay-Local Project
- **Name:** "Stay-Local Project"
- **Icon:** "home"
- **Background Color:** #f9fafb (light gray)
- **Text Color:** #6b7280 (gray)
- **Border Color:** #d1d5db (medium gray)
- **Category:** "travel"

### 3. Beginner Friendly (Example)
- **Name:** "Beginner Friendly"
- **Icon:** "star"
- **Background Color:** #f0fdf4 (light green)
- **Text Color:** #16a34a (green)
- **Border Color:** #86efac (medium green)
- **Category:** "difficulty"

## Update Event Metaobject

### Modify the Event metaobject:

1. **Remove:** `travel_friendly` field (if it exists)
2. **Add:** `tags` field
   - **Type:** Mixed reference
   - **Accepted types:** Tag
   - **Allow multiple:** Yes
   - **Description:** Associated tags for this event

### How to Update:

1. **Go to Shopify Admin → Content → Metaobjects → Event**
2. **Click "Edit definition"**
3. **Remove the old `travel_friendly` field** (if it exists)
4. **Add new field:**
   - **Field name:** `tags`
   - **Type:** Mixed reference
   - **Accepted types:** Select "Tag"
   - **Allow multiple:** Yes ✓
   - **Required:** No (keep optional)
   - **Description:** "Tags associated with this event (travel, difficulty, etc.)"

### Assign Tags to Events:

After creating your Tag metaobjects, go to each Event and:
1. **Turkish Mosaic Lamp Workshop** → Add "Stay-Local Project" tag
2. **Moss Wall Art Workshop** → Add "Air Travel Friendly" tag
3. Other events → Add appropriate tags as needed

## Benefits

- **Reusable:** Tags can be used across multiple events
- **Consistent:** Centralized color management
- **Scalable:** Easy to add new tag types
- **Flexible:** Multiple tags per event
- **Visual:** Custom colors and icons per tag
- **Organized:** Category system for tag management
