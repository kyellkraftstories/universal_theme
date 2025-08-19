# Travel Tags Example - How It Will Look

## Example 1: Terrarium Workshop (Not Air Travel Friendly)

**Event Metaobject Fields:**
- **Travel Friendly**: `No`
- **Certificate Required**: (leave blank - optional)
- **Travel Notes**: `Contains live plants and soil that cannot be transported by air`

**Display Result:**
```
[🚫 Not Air Travel Friendly]
Contains live plants and soil that cannot be transported by air
```

## Example 2: Mosaic Lamp Workshop (Air Travel Friendly)

**Event Metaobject Fields:**
- **Travel Friendly**: `Yes`
- **Certificate Required**: (leave blank - optional)
- **Travel Notes**: `All materials are safe for air travel`

**Display Result:**
```
[⭐ Air Travel Friendly]
All materials are safe for air travel
```

## Example 3: Corporate Team Building (Air Travel Friendly + Certificate)

**Event Metaobject Fields:**
- **Travel Friendly**: `Yes`
- **Certificate Required**: `Yes` (optional field)
- **Travel Notes**: `We provide all necessary certificates for corporate events`

**Display Result:**
```
[⭐ Air Travel Friendly] [📄 Certificate Provided]
We provide all necessary certificates for corporate events
```

## Important Note

**All fields are optional** - the travel tags section will only display if at least one of the three fields has a value. If all fields are left blank, no travel information will be shown.

## Visual Appearance

The tags will appear as colored badges above the workshop title:

- **Green badge** for "Air Travel Friendly" workshops
- **Red badge** for "Not Air Travel Friendly" workshops  
- **Blue badge** for "Certificate Provided" when applicable
- **Italic text** below for travel notes

## Where Travel Information Appears

### **Simple Tags** (Visual badges only)
These appear on workshop cards and collection pages:
1. **Workshop collection pages** (e.g., `/collections/workshops`)
2. **Category event pages** (e.g., `/collections/social-fun`)
3. **Individual workshop cards** throughout the site
4. **Enhanced workshop cards** in various sections

### **Detailed Information** (Full details with notes)
This appears in the **Dynamic Booking Form** within the "Travel & Requirements" section, located in the same container as Duration and Group Size.

## Benefits for Customers

✅ **Clear Information**: Customers immediately know if a workshop can travel
✅ **Booking Confidence**: Reduces confusion about travel restrictions
✅ **Corporate Sales**: Clear information for business clients needing travel
✅ **SEO Enhancement**: Better targeting for travel-related searches
