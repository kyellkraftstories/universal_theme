# Workshop Template Migration Guide

## Overview
This guide explains how to migrate from custom page templates to scalable collection templates for workshop listings. The new system provides better maintainability, SEO benefits, and easier content management.

## Current vs. New System

### Current System (Custom Page Templates)
- **Templates**: `page.craft-classes-honolulu.json`, `page.virtual-workshop-cards.json`, `page.new-york-workshops.json`
- **URLs**: `/pages/craft-classes-in-honolulu`, `/pages/virtual-team-building-events`, `/pages/team-building-events-nyc`
- **Maintenance**: Each location/type requires a separate custom template
- **Scalability**: Poor - adding new locations requires creating new page templates

### New System (Collection Templates)
- **Templates**: 3 reusable collection templates for different use cases
- **URLs**: `/collections/honolulu`, `/collections/virtual`, `/collections/nyc`
- **Maintenance**: Single template works for all locations of the same type
- **Scalability**: Excellent - new locations just need new collections

## Available Collection Templates

### 1. `collection.workshops-location.json` (Generic Template)
**Best for**: Any workshop collection that needs maximum flexibility
- Dynamic collection handling with `{{ collection.handle }}`
- Adaptable content and messaging
- Standard workshop features

### 2. `collection.virtual-workshops.json` (Virtual-Specific)
**Best for**: Virtual workshops and online team building events
- Virtual-specific messaging and features
- Global shipping emphasis
- Time zone coordination messaging
- Remote team building focus

### 3. `collection.location-workshops.json` (Location-Specific)
**Best for**: Physical location workshops (Honolulu, NYC, SF, etc.)
- Location-specific messaging
- Studio visit information
- Walk-in welcome messaging
- Local community focus

## Migration Steps

### Step 1: Create Collections
Create Shopify collections for each location/type:
```
/collections/honolulu -> Honolulu workshops
/collections/virtual -> Virtual workshops  
/collections/nyc -> NYC workshops
/collections/sf -> San Francisco workshops
```

### Step 2: Choose Template for Each Collection
| Collection | Recommended Template | Reason |
|------------|---------------------|---------|
| `virtual` | `collection.virtual-workshops.json` | Virtual-specific features |
| `honolulu` | `collection.location-workshops.json` | Physical location |
| `nyc` | `collection.location-workshops.json` | Physical location |
| `sf` | `collection.location-workshops.json` | Physical location |

### Step 3: Customize Template Settings
For each collection, customize the template in the Shopify admin:

#### Virtual Workshops
- Update hero image to virtual-focused imagery
- Customize messaging for global reach
- Set collection to "virtual"
- Update blog reference to virtual-focused posts

#### Location Workshops  
- Update hero image to location-specific imagery
- Customize location details in hero section
- Add specific address and contact info
- Update navigation active item ID

### Step 4: Content Migration
Migrate content from existing page templates:

#### From `page.craft-classes-honolulu.json`:
- Hero image: `shopify://shop_images/hawaii.jpg`
- Collection: "honolulu"  
- Location text: "15 N Pauahi St, Honolulu, HI 96817"
- Navigation ID: "honolulu"

#### From `page.virtual-workshop-cards.json`:
- Hero image: `shopify://shop_images/text-image.png`
- Collection: "virtual"
- Virtual-specific messaging
- Navigation ID: "virtual"

#### From `page.new-york-workshops.json`:
- Hero image: `shopify://shop_images/offsite_team_building_events.png`
- Collection: "nyc" (needs to be created)
- NYC-specific messaging
- Navigation ID: "nyc"

### Step 5: Update Navigation
Update the navigation menu system:
- Create "workshops-menu" navigation group if it doesn't exist
- Add menu items for each collection:
  - Virtual Workshops → `/collections/virtual`
  - Honolulu Studios → `/collections/honolulu` 
  - NYC Workshops → `/collections/nyc`

### Step 6: Set Up Redirects
Create redirects for existing page URLs:
```
/pages/craft-classes-in-honolulu → /collections/honolulu
/pages/virtual-team-building-events → /collections/virtual  
/pages/team-building-events-nyc → /collections/nyc
```

## Benefits of Migration

### 1. Scalability
- **Before**: Adding a new location required creating a custom page template
- **After**: Adding a new location only requires creating a collection

### 2. SEO Benefits
- Collection pages have better SEO structure
- Product listings provide rich schema markup
- Better internal linking structure

### 3. Content Management
- Workshops are managed as products in collections
- Easy to add/remove workshops without template changes
- Automatic sorting and filtering capabilities

### 4. Consistency
- All workshop pages use the same proven template structure
- Consistent user experience across locations
- Standardized conversion funnels

### 5. Maintenance
- **Before**: Changes needed in multiple template files
- **After**: Changes made once in the template affect all instances

## Template Features

### Common Features (All Templates)
- **Hero Section**: Customizable images and messaging
- **Event Collection Display**: Automatic workshop listing from collection
- **Category Filtering**: Filter workshops by type/category
- **Company Logos**: Social proof section
- **Benefits Cards**: Customizable benefit messaging
- **How It Works**: Process explanation with icons
- **Customer Reviews**: Dynamic review integration
- **Blog Posts**: Related content section
- **Contact Form**: Lead capture

### Virtual-Specific Features
- Global shipping messaging
- Time zone coordination info
- Virtual platform mentions (Zoom, Google Meet)
- Remote team building focus

### Location-Specific Features  
- Studio address and details
- Walk-in welcome messaging
- Local community focus
- Parking and directions info

## Implementation Checklist

- [ ] Create collections for each location/type
- [ ] Choose appropriate template for each collection
- [ ] Migrate hero images and text content
- [ ] Update navigation menus
- [ ] Set up URL redirects
- [ ] Test each collection page
- [ ] Update internal links throughout site
- [ ] Monitor analytics for traffic patterns
- [ ] Train team on new collection management

## Future Scalability

With this new system, adding new locations is simple:

1. **Create Collection**: Add new collection in Shopify admin
2. **Add Products**: Move existing workshop products to the collection
3. **Customize Content**: Update hero section and location details in theme customizer
4. **Update Navigation**: Add menu item for new location

No template development required!

## Support

If you need assistance with the migration:
- Template customization can be done through Shopify admin
- Collection setup requires admin access
- URL redirects may need developer assistance

The new collection-based system provides a much more scalable and maintainable approach to workshop listings while preserving all the design and functionality of the original page templates. 