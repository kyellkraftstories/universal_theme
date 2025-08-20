# Travel-Friendly Tags Setup for Event Metaobjects

## Overview
This guide explains how to add travel-friendly tags to your Event metaobjects in Shopify Admin to help customers understand which workshops are suitable for air travel.

## Step 1: Update Event Metaobject Definition in Shopify Admin

### Go to Shopify Admin → Settings → Custom Data → Metaobjects → Event

### Add These New Fields:

#### 1. Travel Friendly (Optional)
- **Field Type**: `Single line text` OR `Boolean`
- **Field Name**: `travel_friendly`
- **Field ID**: `travel_friendly`
- **Validation**: Optional
- **Options**: 
  - `Yes` or `true` (for air travel-friendly workshops)
  - `No` or `false` (for workshops that cannot travel by air)
  - Leave blank if not applicable

#### 2. Certificate Required (Optional)
- **Field Type**: `Single line text` OR `Boolean`
- **Field Name**: `certificate_required`
- **Field ID**: `certificate_required`
- **Validation**: Optional
- **Options**: 
  - `Yes` or `true` (if workshop requires special certificates)
  - `No` or `false` (if no special certificates needed)
  - Leave blank if not applicable

#### 3. Travel Notes (Optional)
- **Field Type**: `Multi-line text`
- **Field Name**: `travel_notes`
- **Field ID**: `travel_notes`
- **Validation**: Optional
- **Description**: Additional notes about travel requirements, restrictions, or special considerations

## Step 2: Example Values for Different Workshop Types

### Terrarium Workshop
- **Travel Friendly**: `No`
- **Certificate Required**: (leave blank)
- **Travel Notes**: `Contains live plants and soil that cannot be transported by air`

### Mosaic Lamp Workshop
- **Travel Friendly**: `Yes`
- **Certificate Required**: (leave blank)
- **Travel Notes**: `All materials are safe for air travel`

### Corporate Team Building
- **Travel Friendly**: `Yes`
- **Certificate Required**: `Yes`
- **Travel Notes**: `We provide all necessary certificates for corporate events`

## Step 3: Update Existing Events
After adding the fields, go through your existing Event metaobjects and set the appropriate values for each workshop type.

## How It Works

### **Two Display Locations:**

1. **Workshop Cards & Collections** - Simple visual tags only
   - Shows just the travel-friendly status (Yes/No)
   - Clean, minimal design for quick scanning

2. **Dynamic Booking Form** - Detailed information
   - Full travel details including certificates and notes
   - Located in the "Travel & Requirements" section
   - Same container as Duration and Group Size

## Benefits
✅ **Customer Clarity**: Customers know which workshops can travel
✅ **Booking Confidence**: Reduces confusion about travel restrictions
✅ **Corporate Sales**: Clear information for business clients
✅ **SEO Enhancement**: Better targeting for travel-related searches
