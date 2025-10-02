# Workshop Metafields Setup Guide

## 🎯 **Overview**
This guide shows how to set up metafields so multiple workshop pages can use the same template but display unique content for each workshop.

## 📋 **Step 1: Create Page Metafields in Shopify Admin**

### **Go to: Settings → Metafields → Pages**

Create these metafields for workshop pages:

### **1. Workshop Hero Image**
```
Namespace and key: workshop.hero_image
Type: File
Description: Main workshop hero image
```

### **2. Workshop Gallery Images**
```
Namespace and key: workshop.gallery_images  
Type: List of files
Description: Workshop step-by-step images (up to 10)
```

### **3. Workshop Title**
```
Namespace and key: workshop.title
Type: Single line text
Description: Workshop title (fallback to page title if empty)
```

### **4. Workshop Description**
```
Namespace and key: workshop.description
Type: Multi-line text
Description: Workshop detailed description
```

### **5. Workshop Price**
```
Namespace and key: workshop.price
Type: Money
Description: Workshop price
```

### **6. Workshop Duration**
```
Namespace and key: workshop.duration
Type: Single line text
Description: Workshop duration (e.g., "90 minutes", "2 hours")
```

### **7. Workshop Difficulty Level**
```
Namespace and key: workshop.difficulty_level
Type: Single line text
Description: Beginner, Intermediate, or Advanced
```

### **8. Workshop Materials**
```
Namespace and key: workshop.materials
Type: Multi-line text
Description: List of materials included in the workshop
```

## 🔧 **Step 2: Set Up Workshop Pages**

### **Create Workshop Pages with Metafields:**

1. **Create Turkish Mosaic Lamp Page:**
   - **Title**: "Turkish Mosaic Lamp Workshop"
   - **Template**: "Workshop Metafield"
   - **Fill Metafields**:
     - Hero Image: Upload mosaic lamp hero image
     - Gallery Images: Upload 5-6 step-by-step mosaic images
     - Description: "Learn traditional Turkish mosaic techniques..."
     - Price: $75.00
     - Duration: "90 minutes"
     - Difficulty: "Beginner"
     - Materials: "Glass tiles, grout, lamp base, adhesive, tools"

2. **Create Terrarium Workshop Page:**
   - **Title**: "Sip & Terrarium Workshop"
   - **Template**: "Workshop Metafield" (same template!)
   - **Fill Metafields**:
     - Hero Image: Upload terrarium hero image
     - Gallery Images: Upload terrarium creation process images
     - Description: "Create your own mini ecosystem..."
     - Price: $65.00
     - Duration: "2 hours"
     - Difficulty: "Beginner"
     - Materials: "Glass container, plants, soil, decorative stones"

3. **Create Pottery Workshop Page:**
   - **Title**: "Hand-Thrown Pottery Class"
   - **Template**: "Workshop Metafield" (same template!)
   - **Fill Metafields**:
     - Hero Image: Upload pottery wheel image
     - Gallery Images: Upload pottery throwing process
     - Description: "Learn wheel throwing techniques..."
     - Price: $85.00
     - Duration: "3 hours"
     - Difficulty: "Intermediate"
     - Materials: "Clay, pottery tools, glazes, kiln firing"

## 🎨 **Step 3: How It Works**

### **Template Structure:**
```
page.workshop-metafield.json
├── Workshop Hero (Metafield) → Pulls from workshop.* metafields
├── Workshop Gallery (Metafield) → Displays workshop.gallery_images
├── Materials Info → Shows workshop.materials
├── Additional Sections → Can be enabled/disabled per page
```

### **Unique Content Per Page:**
Each page using the template will show completely different content:

**Turkish Mosaic Page:**
- Hero: Mosaic lamp image + "$75, 90 minutes, Beginner"
- Gallery: Mosaic step-by-step images
- Materials: "Glass tiles, grout, lamp base..."

**Terrarium Page:**
- Hero: Terrarium image + "$65, 2 hours, Beginner"  
- Gallery: Terrarium creation images
- Materials: "Glass container, plants, soil..."

**Pottery Page:**
- Hero: Pottery wheel image + "$85, 3 hours, Intermediate"
- Gallery: Pottery throwing images
- Materials: "Clay, pottery tools, glazes..."

## 🚀 **Step 4: Customization Options**

### **Enable/Disable Sections Per Page:**
Even though pages use the same template, you can enable different sections:

**Turkish Mosaic Page:**
- ✅ Hero (Metafield)
- ✅ Gallery (Metafield)
- ✅ Materials Info
- ✅ Booking Form
- ❌ Testimonials
- ❌ FAQ

**Terrarium Page:**
- ✅ Hero (Metafield)
- ✅ Gallery (Metafield)
- ✅ Materials Info
- ✅ Testimonials
- ✅ FAQ
- ❌ Booking Form

### **Fallback Content:**
If metafields are empty, sections will show fallback content from template settings.

## 💡 **Benefits of This Approach:**

### ✅ **Advantages:**
- **One Template**: Maintain one template for all workshops
- **Unique Content**: Each page shows completely different content
- **Easy Management**: Update content through page metafields
- **Scalable**: Add new workshops easily
- **Consistent Design**: All workshops have the same visual structure
- **SEO Friendly**: Each page has unique content and metadata

### ✅ **Content Management:**
- **Non-Technical**: Content editors can update metafields easily
- **Visual**: Upload images directly through Shopify admin
- **Structured**: Consistent data format across all workshops
- **Flexible**: Enable/disable sections as needed

## 🔧 **Step 5: Testing Your Setup**

1. **Create Test Pages**: Set up 2-3 workshop pages with different metafield content
2. **Verify Uniqueness**: Ensure each page shows different images and text
3. **Test Fallbacks**: Leave some metafields empty to test fallback content
4. **Mobile Check**: Verify responsive design on mobile devices

## 📊 **Template vs Metafield Comparison:**

### **Before (Template Sharing Issue):**
```
Turkish Mosaic → workshop-detail template → Shared content ❌
Terrarium → workshop-detail template → Shared content ❌
```

### **After (Metafield Solution):**
```
Turkish Mosaic → workshop-metafield template → Unique mosaic content ✅
Terrarium → workshop-metafield template → Unique terrarium content ✅
Pottery → workshop-metafield template → Unique pottery content ✅
```

## 🎯 **Result:**
**One template, unlimited unique workshop pages!** Each page displays completely different content based on its metafields while maintaining consistent design and functionality.

This approach gives you the best of both worlds:
- **Template efficiency** (one template to maintain)
- **Content uniqueness** (each page completely different)
- **Easy management** (visual metafield editing)
- **Scalability** (add unlimited workshop pages)