# Dynamic Workshop Metaobjects Setup Guide

## Overview
This guide explains how to set up **metaobjects** in Shopify to power the dynamic workshop content system. With this setup, you can manage all workshop page content through the Shopify admin without touching code.

## Benefits of This System

✅ **One Template** - Use `collection.workshops-dynamic.json` for all workshop collections
✅ **Content Management** - Edit all content in Shopify admin (no code changes)
✅ **Toggleable Sections** - Turn sections on/off per collection
✅ **Flexible Content** - Images, text, buttons all customizable
✅ **Scalable** - New locations only need new metaobjects

## Required Metaobject Setup

### 1. Create Workshop Config Metaobject Definition

In **Shopify Admin → Settings → Custom Data → Metaobjects**:

**Create New Definition:**
- **Type**: `workshop_config`
- **Name**: `Workshop Config`
- **Access**: `Admin API`

### 2. Add These Fields to Workshop Config

#### Hero Section Fields
```
hero_image          | File    | Hero Image
hero_subheading     | Text    | Hero Subheading (e.g., "Virtual Workshops")
hero_title          | Text    | Hero Title (e.g., "Craft unforgettable moments")
hero_content        | Rich Text | Hero Description Content
hero_primary_button_text   | Text | Primary Button Text
hero_primary_button_url    | URL  | Primary Button URL
hero_secondary_button_text | Text | Secondary Button Text
hero_secondary_button_url  | URL  | Secondary Button URL
kit_content_image   | File    | Kit Content Photo
kit_content_list    | Rich Text | Kit Content List
```

#### Benefits Section Fields
```
benefits_title      | Text         | Benefits Section Title
benefits_subtitle   | Text         | Benefits Section Subtitle
benefits           | References   | List of Benefit Items (reference workshop_benefit)
```

#### Process Section Fields
```
process_title       | Text         | Process Section Title  
process_subtitle    | Text         | Process Section Subtitle
process_steps      | References   | List of Process Steps (reference workshop_step)
```

#### Location Section Fields
```
location_title      | Text    | Location Section Title
location_content    | Rich Text | Location Description
location_image      | File    | Location Image
location_address    | Text    | Physical Address
location_phone      | Text    | Phone Number
location_hours      | Text    | Operating Hours
```

#### Images with Text Section Fields
```
images_text_title    | Text         | Images with Text Section Title
images_text_subtitle | Text         | Images with Text Section Subtitle  
images_text_blocks   | References   | List of Image Text Blocks (reference workshop_image_text)
```

#### Testimonials Section Fields
```
testimonials_title  | Text         | Testimonials Section Title
testimonials       | References   | List of Testimonials (reference workshop_testimonial)
```

### 3. Create Supporting Metaobject Definitions

#### Workshop Benefit Definition
**Type**: `workshop_benefit`
```
title               | Text    | Benefit Title
description         | Text    | Benefit Description
icon               | File    | Benefit Icon Image
```

#### Workshop Step Definition  
**Type**: `workshop_step`
```
title               | Text    | Step Title
description         | Text    | Step Description
icon               | File    | Step Icon Image
```

#### Workshop Image Text Definition
**Type**: `workshop_image_text`
```
title              | Text      | Block Title
content            | Rich Text | Block Content
image              | File      | Block Image
button_text        | Text      | Button Text (optional)
button_url         | URL       | Button URL (optional)
```

#### Workshop Testimonial Definition
**Type**: `workshop_testimonial`
```
quote              | Text    | Testimonial Quote
author_name        | Text    | Author Name
author_title       | Text    | Author Title/Company
author_image       | File    | Author Photo
```

## Example Metaobject Entries

### Virtual Workshop Config (`workshop_config.virtual`)

```yaml
# Hero Section
hero_image: virtual-workshops-hero.jpg
hero_subheading: "Virtual Workshops"
hero_title: "Craft unforgettable moments, anywhere in the world"
hero_content: "<p>Bring hands-on creativity to your team, friends, or family — from your living room to our studios worldwide.</p><p>✓ Kits shipped to 50+ countries<br/>✓ Coordinated scheduling across time zones<br/>✓ Expert guided instruction</p>"
hero_primary_button_text: "Book Virtual Workshop"
hero_primary_button_url: "/pages/contact"
hero_secondary_button_text: "Call Us"
hero_secondary_button_url: "tel:+16502003809"

# Benefits Section
benefits_title: "Why Choose Virtual Workshops"
benefits_subtitle: "Perfect for remote teams and global participants"
benefits: [virtual_benefit_1, virtual_benefit_2, virtual_benefit_3]

# Process Section
process_title: "How Virtual Workshops Work"
process_subtitle: "Simple steps to creative team building"
process_steps: [virtual_step_1, virtual_step_2, virtual_step_3]

# Location Section (disabled for virtual)
location_title: ""
location_content: ""
location_image: ""
location_address: ""
location_phone: ""
location_hours: ""

# Images with Text Section
images_text_title: "Why Virtual Workshops Work"
images_text_subtitle: "See how teams around the world create together"
images_text_blocks: [virtual_image_text_1, virtual_image_text_2]

# Testimonials
testimonials_title: "What Remote Teams Say"
testimonials: [virtual_testimonial_1, virtual_testimonial_2]
```

### Honolulu Workshop Config (`workshop_config.honolulu`)

```yaml
# Hero Section  
hero_image: honolulu-studio.jpg
hero_subheading: "Honolulu Studio"
hero_title: "Craft Classes in Honolulu"
hero_content: "<p>KraftStories is a boutique event studio that brings people together through creative, hands-on workshops in China Town.</p><p>📍 15 N Pauahi St, Honolulu, HI 96817<br/>🚶‍♀️ Walk-ins welcome<br/>📞 Call us for group bookings</p>"
hero_primary_button_text: "Contact Us"
hero_primary_button_url: "/pages/contact"
hero_secondary_button_text: "Call Studio"
hero_secondary_button_url: "tel:+16502003809"

# Benefits Section
benefits_title: "Why Choose Our Honolulu Studio"
benefits_subtitle: "Beautiful local studio in the heart of Honolulu"
benefits: [honolulu_benefit_1, honolulu_benefit_2, honolulu_benefit_3]

# Process Section
process_title: "How In-Person Workshops Work"
process_subtitle: "Simple steps to creative experiences"
process_steps: [local_step_1, local_step_2, local_step_3]

# Location Section (enabled for location-based)
location_title: "Visit Our Honolulu Studio"
location_content: "<p>Our beautiful studio in Chinatown offers a welcoming space for creativity and connection.</p>"
location_image: honolulu-studio-interior.jpg
location_address: "15 N Pauahi St, Honolulu, HI 96817"
location_phone: "(650) 200-3809"
location_hours: "Tuesday - Sunday, 10am - 8pm"

# Testimonials
testimonials_title: "What Our Honolulu Community Says"
testimonials: [honolulu_testimonial_1, honolulu_testimonial_2]
```

## Template Usage

### 1. Collection Template Assignment

**How Templates Get Applied:**

- **Automatic**: `collection.virtual.json` auto-applies to "virtual" collection
- **Automatic**: `collection.honolulu.json` auto-applies to "honolulu" collection  
- **Manual**: `collection.workshops-dynamic.json` can be selected for any collection

### 2. Section Toggles

**In Theme Customizer** for each collection:

```
Dynamic Workshop Content Section:
☑️ Show Dynamic Hero          (Override hero with metaobject)
☑️ Show Benefits Section      (Display benefits from metaobject)
☑️ Show Process/How It Works  (Display process steps)
☐ Show Location Information   (For physical locations only)
☐ Show Images with Text       (Flexible image + content blocks)
☐ Show Testimonials          (Customer testimonials)
```

### 3. Metaobject Linking

**The system automatically links:**
- Collection `virtual` → Metaobject `workshop_config.virtual`
- Collection `honolulu` → Metaobject `workshop_config.honolulu`
- Collection `nyc` → Metaobject `workshop_config.nyc`

## Implementation Steps

### Step 1: Create Metaobject Definitions
1. Go to **Shopify Admin → Settings → Custom Data → Metaobjects**
2. Create all 4 metaobject definitions above
3. Configure fields exactly as specified

### Step 2: Create Content Entries
1. Create benefit entries (e.g., `virtual_benefit_1`, `honolulu_benefit_1`)
2. Create step entries (e.g., `virtual_step_1`, `local_step_1`)
3. Create image text block entries (e.g., `virtual_image_text_1`, `honolulu_image_text_1`)
4. Create testimonial entries
5. Create main workshop config entries for each collection

#### Example: Create Images with Text Blocks
In **Metaobjects → Workshop Image Text**:

**virtual_image_text_1:**
- Handle: `virtual_image_text_1`
- Title: `Global Team Connection`
- Content: `<p>Watch teams from different continents come together through hands-on creativity. Our virtual workshops break down geographical barriers and create real connections.</p>`
- Image: Upload team collaboration image
- Button Text: `See Success Stories`
- Button URL: `/pages/reviews`

**virtual_image_text_2:**
- Handle: `virtual_image_text_2`  
- Title: `Professional Kit Delivery`
- Content: `<p>Every participant receives a complete craft kit with premium materials. We handle customs, shipping, and packaging so you can focus on the creative experience.</p>`
- Image: Upload kit packaging image
- Button Text: `Learn About Kits`
- Button URL: `/collections/craft-kit-for-adults`

### Step 3: Assign Template
1. Go to **Online Store → Themes → Customize**
2. Navigate to collection page
3. Select template: **"workshops-dynamic"**
4. Configure section toggles as needed

### Step 4: Test and Customize
1. Visit collection pages to see dynamic content
2. Edit metaobjects to update content instantly
3. Toggle sections on/off in theme customizer

## Benefits Summary

### For Content Managers
- ✅ Edit all content in Shopify admin
- ✅ No code changes needed
- ✅ Preview changes instantly
- ✅ Control which sections show

### For Developers  
- ✅ One template for all collections
- ✅ Maintainable codebase
- ✅ Consistent structure
- ✅ Easy to extend

### For Business
- ✅ Quick location scaling
- ✅ Brand consistency
- ✅ Easy A/B testing
- ✅ Future-proof system

## Example Workflow: Adding New Location

**Adding San Francisco Collection:**

1. **Create Collection**: Add "sf" collection in Shopify
2. **Create Metaobject**: Add `workshop_config.sf` entry
3. **Add Content**: Fill in SF-specific text, images, benefits
4. **Assign Template**: Set collection to use `workshops-dynamic` template
5. **Configure Sections**: Toggle on location info, customize others

**Time Required: 15 minutes (vs. hours of development)**

This system gives you the flexibility of custom templates with the ease of content management! 🎉 