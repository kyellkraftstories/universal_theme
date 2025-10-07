# Booking Form Metafields Setup Guide

## 🎯 **Overview**
This guide shows how to set up metafields for the booking form so each page can have unique booking information while using the same booking form section.

## 📋 **Step 1: Create Page Metafields in Shopify Admin**

### **Go to: Settings → Metafields → Pages**

Create these metafields for booking form dynamic content:

### **1. Host Bio**
```
Namespace and key: booking.host_bio
Type: Multi-line text
Description: Host biography and background information
```

### **2. Price Per Person**
```
Namespace and key: booking.price_per_person
Type: Decimal number
Description: Workshop price per participant (supports decimals like 49.99)
```

### **3. Discount Tier 1 - Participants**
```
Namespace and key: booking.discount_threshold_1
Type: Integer
Description: Number of participants for first discount tier
```

### **4. Discount Tier 1 - Percentage**
```
Namespace and key: booking.discount_rate_1
Type: Decimal number  
Description: Discount percentage for first tier (e.g., 10.5 for 10.5% off)
```

### **5. Discount Tier 2 - Participants**
```
Namespace and key: booking.discount_threshold_2
Type: Decimal number
Description: Number of participants for second discount tier
```

### **6. Discount Tier 2 - Percentage**
```
Namespace and key: booking.discount_rate_2
Type: Integer
Description: Discount percentage for second tier (whole numbers)
```

### **7. Event Type**
```
Namespace and key: booking.event_type
Type: Single line text
Description: Type of event (Virtual/In-person/Hybrid/Workshop/Team Building)
```

### **8. Location Address 1**
```
Namespace and key: booking.location_address_1
Type: Multi-line text
Description: Primary event location address
```

### **9. Location Address 2**
```
Namespace and key: booking.location_address_2
Type: Multi-line text
Description: Alternative event location address
```

### **10. Review Count**
```
Namespace and key: booking.review_count
Type: Decimal number
Description: Number of reviews (supports decimals like 324.5)
```

### **11. Mark as New**
```
Namespace and key: booking.is_new
Type: True/False
Description: Whether to show "NEW" badge on the event
```

### **12. Lead Time**
```
Namespace and key: booking.lead_time
Type: Integer
Description: Number of days advance booking required
```

### **13. Public Event Day**
```
Namespace and key: booking.public_event_day
Type: Single line text
Description: Day(s) when public events are held (e.g., "Saturdays", "Weekends")
```

## 🔧 **Step 2: Configure Pages with Metafields**

### **Example: Turkish Mosaic Workshop Page**

1. **Go to:** Pages → "Turkish Mosaic Lamp Workshop"
2. **Scroll to:** Metafields section
3. **Fill in booking metafields:**

```
Host Bio: "Hi! I'm Nur, an expert in Turkish mosaic art with over 8 years of experience. I've taught hundreds of students the traditional techniques passed down through generations..."

Price Per Person: 75.00

Discount Tier 1 (Participants): 8
Discount Tier 1 (% Off): 10.0

Discount Tier 2 (Participants): 15.0
Discount Tier 2 (% Off): 15

Event Type: "Workshop"

Location Address 1: "123 Art Studio Lane
San Francisco, CA 94102
Studio B - 2nd Floor"

Location Address 2: "456 Creative Space Ave
Oakland, CA 94610
Room 12A"

Review Count: 487.0

Mark as New: false

Lead Time: 3

Public Event Day: "Saturdays and Sundays"
```

### **Example: Terrarium Workshop Page**

```
Host Bio: "I'm Sarah, a botanical enthusiast and terrarium specialist. I've been creating miniature ecosystems for 5 years and love sharing this peaceful craft..."

Price Per Person: 65.50

Discount Tier 1 (Participants): 10
Discount Tier 1 (% Off): 12.5

Discount Tier 2 (Participants): 20.0
Discount Tier 2 (% Off): 20

Event Type: "Team Building"

Location Address 1: "789 Garden Center
Berkeley, CA 94705
Greenhouse Workshop Space"

Location Address 2: "321 Nature Studio
Mill Valley, CA 94941
Indoor Garden Room"

Review Count: 234.5

Mark as New: true

Lead Time: 2

Public Event Day: "Friday evenings and weekends"
```

## 🎯 **Step 3: How It Works**

### **Dynamic Content Display:**

Each page using the booking form will automatically display its unique metafield content:

**Turkish Mosaic Page:**
- Shows Nur's bio and Turkish mosaic expertise
- Price: $75.00 per person
- Discounts: 10% at 8 people, 15% at 15 people
- Event Type: "Workshop"
- San Francisco locations

**Terrarium Page:**
- Shows Sarah's bio and botanical background  
- Price: $65.50 per person
- Discounts: 12.5% at 10 people, 20% at 20 people
- Event Type: "Team Building"
- Berkeley/Mill Valley locations
- Shows "NEW" badge

### **Fallback Behavior:**
If metafields are empty, the booking form will show the default values from the section settings.

## 💡 **Benefits:**

### ✅ **Content Management:**
- **Easy Updates**: Change booking info through page metafields
- **No Code Required**: Content editors can update everything visually
- **Consistent Layout**: Same booking form design across all pages
- **Unique Pricing**: Each workshop can have different prices and discounts

### ✅ **Advanced Features:**
- **Flexible Event Types**: Support for various event formats
- **Multiple Locations**: Different addresses per workshop
- **Dynamic Pricing**: Custom discount tiers per event
- **Lead Time Control**: Different booking advance requirements
- **Review Management**: Unique review counts per workshop

## 🚀 **Usage Examples:**

### **Workshop Variations:**
```
Pottery Class:
├── Price: $85.00
├── Event Type: "Workshop"
├── Lead Time: 5 days
├── Host: Master potter with 15 years experience
└── Discounts: 8% at 6 people, 15% at 12 people

Corporate Team Building:
├── Price: $120.00  
├── Event Type: "Team Building"
├── Lead Time: 14 days
├── Host: Corporate facilitator and team dynamics expert
└── Discounts: 15% at 15 people, 25% at 30 people

Virtual Paint Night:
├── Price: $45.50
├── Event Type: "Virtual / Live Hosted Event"
├── Lead Time: 1 day
├── Host: Artist and virtual event specialist
└── Discounts: 5% at 20 people, 10% at 50 people
```

## 🔧 **Testing Your Setup:**

1. **Create 2-3 pages** with different metafield values
2. **Add booking form section** to each page
3. **Verify unique content** displays on each page
4. **Test booking flow** with different pricing and discounts
5. **Check responsive design** on mobile devices

## 📊 **Result:**

**One booking form section, unlimited unique configurations!** Each page displays completely different:
- Host information and photos
- Pricing and discount structures  
- Event types and locations
- Lead times and scheduling
- Review counts and badges

This approach gives you **maximum flexibility** with **minimum maintenance** - update the booking form code once, and all pages benefit from improvements while maintaining their unique content.

## 🎯 **Pro Tips:**

1. **Consistent Naming**: Use clear, descriptive metafield names
2. **Fallback Values**: Always set reasonable defaults in section settings
3. **Testing**: Test with empty metafields to ensure fallbacks work
4. **Documentation**: Keep track of which metafields each page uses
5. **Bulk Updates**: Use CSV imports for multiple page updates

Your booking form is now ready for **scalable, dynamic content management**! 🚀