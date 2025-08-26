# Dynamic Team Building Content System

## Overview
This system allows you to create unlimited team building pages with different content, keywords, and targeting through Shopify metaobjects. Perfect for scaling your Honolulu team building business across different niches.

## Benefits
✅ **Multiple Targeted Pages** - Create pages for startups, corporates, tech companies, etc.
✅ **Keyword Optimization** - Each page targets specific search terms
✅ **Content Management** - Edit all content in Shopify admin
✅ **Rapid Scaling** - Launch new pages in minutes, not hours
✅ **SEO Optimized** - Dynamic schemas and meta tags

## Required Metaobject Definitions

### 1. Team Building Config (`team_building_config`)

**Fields:**
```
page_slug              | Text      | URL slug (e.g., "startup-team-building")
target_keywords        | Text      | Primary keywords (e.g., "startup team building honolulu")
page_title            | Text      | SEO page title
meta_description      | Text      | SEO meta description

# Hero Section
hero_subheading       | Text      | Hero subheading (e.g., "For Startups")
hero_title           | Text      | Hero main title
hero_description     | Rich Text | Hero description content
hero_image           | File      | Hero background image
hero_button_text     | Text      | Primary CTA button
hero_button_url      | URL       | Primary CTA link
hero_phone_text      | Text      | Phone button text
hero_phone_number    | Text      | Phone number

# Target Audience Section
audience_title       | Text      | Target audience section title
audience_subtitle    | Text      | Target audience subtitle
audience_description | Rich Text | Description of target audience
audience_image       | File      | Target audience image

# Benefits Section
benefits_title       | Text      | Benefits section title
benefits_subtitle    | Text      | Benefits section subtitle
benefits_list        | References| List of benefits (reference team_building_benefit)

# Process Section
process_title        | Text      | Process section title
process_subtitle     | Text      | Process section subtitle
process_steps        | References| List of process steps (reference team_building_step)

# Social Proof Section
stats_title          | Text      | Stats section title
stats_subtitle       | Text      | Stats section subtitle
custom_stats         | References| Custom stats (reference team_building_stat)

# Workshop Gallery
gallery_title        | Text      | Gallery section title
gallery_collection   | Reference | Featured collection
gallery_description  | Rich Text | Gallery description

# Location Section
show_location        | Boolean   | Show location section
location_title       | Text      | Location section title
location_description | Rich Text | Location description
location_features    | References| Location features (reference location_feature)

# CTA Section
cta_title           | Text      | Final CTA title
cta_description     | Rich Text | Final CTA description
cta_button_text     | Text      | Final CTA button
cta_button_url      | URL       | Final CTA link
```

### 2. Team Building Benefit (`team_building_benefit`)

**Fields:**
```
icon                | Text      | Icon name (from icon pack)
title              | Text      | Benefit title
description        | Text      | Benefit description
order              | Number    | Display order
```

### 3. Team Building Step (`team_building_step`)

**Fields:**
```
step_number        | Number    | Step number (1, 2, 3, etc.)
icon              | Text      | Icon name
title             | Text      | Step title
description       | Text      | Step description
```

### 4. Team Building Stat (`team_building_stat`)

**Fields:**
```
number            | Text      | Stat number (e.g., "500+")
label             | Text      | Stat label (e.g., "Companies Served")
description       | Text      | Stat description
```

### 5. Location Feature (`location_feature`)

**Fields:**
```
icon              | Text      | Icon name
title             | Text      | Feature title
description       | Text      | Feature description
```

## Example Page Configurations

### 1. Startup Team Building (`team_building_config.startup`)
```yaml
page_slug: "startup-team-building-honolulu"
target_keywords: "startup team building honolulu, team building for startups hawaii"
page_title: "Startup Team Building Activities in Honolulu | KraftStories"
meta_description: "Creative team building workshops perfect for Hawaii startups. Build culture, boost morale, and strengthen teams through hands-on craft experiences."

hero_subheading: "For Growing Startups"
hero_title: "Build Your Team Culture Through Creative Workshops"
hero_description: "<p>Help your startup team bond, collaborate, and build the strong culture that fuels growth. Our hands-on workshops are perfect for teams of 8-25 people.</p>"
audience_title: "Perfect for Startup Teams"
audience_description: "<p>Startups need more than just great ideas—they need teams that work seamlessly together. Our creative workshops help new teams build trust, improve communication, and establish the collaborative culture that drives success.</p>"
```

### 2. Corporate Team Building (`team_building_config.corporate`)
```yaml
page_slug: "corporate-team-building-honolulu"
target_keywords: "corporate team building honolulu, business team building hawaii"
page_title: "Corporate Team Building Events in Honolulu | Professional Workshops"
meta_description: "Professional team building workshops for corporate groups in Honolulu. Strengthen departments, improve communication, and boost employee engagement."

hero_subheading: "For Corporate Teams"
hero_title: "Professional Team Building That Delivers Results"
hero_description: "<p>Strengthen your corporate culture with professionally facilitated workshops designed for business teams. Perfect for quarterly meetings, retreats, and department bonding.</p>"
audience_title: "Designed for Corporate Success"
audience_description: "<p>Corporate teams need structured activities that deliver measurable results. Our workshops improve communication, break down silos, and create lasting connections between departments.</p>"
```

### 3. Tech Company Team Building (`team_building_config.tech`)
```yaml
page_slug: "tech-team-building-honolulu"
target_keywords: "tech team building honolulu, software team building hawaii"
page_title: "Tech Team Building Activities in Honolulu | For Software Teams"
meta_description: "Creative team building workshops designed for tech companies and software teams in Honolulu. Build better collaboration in your development teams."

hero_subheading: "For Tech Teams"
hero_title: "Get Your Developers Away From Screens"
hero_description: "<p>Give your tech team a refreshing break from code with hands-on creative workshops. Perfect for sprint retrospectives, hackathon recovery, and cross-team collaboration.</p>"
audience_title: "Built for Tech Culture"
audience_description: "<p>Tech teams spend their days solving complex problems—but they rarely get to create something tangible together. Our workshops provide that missing piece while building stronger team dynamics.</p>"
```

### 4. Remote Team Building (`team_building_config.remote`)
```yaml
page_slug: "remote-team-building-honolulu"
target_keywords: "remote team building honolulu, hybrid team building hawaii"
page_title: "Remote & Hybrid Team Building in Honolulu | Bring Teams Together"
meta_description: "Team building workshops for remote and hybrid teams visiting Honolulu. Create in-person connections for distributed teams through creative experiences."

hero_subheading: "For Remote & Hybrid Teams"
hero_title: "Finally Meet Your Team In Person"
hero_description: "<p>Turn your Honolulu company retreat into an unforgettable team building experience. Perfect for remote teams meeting in person or hybrid teams strengthening bonds.</p>"
audience_title: "Perfect for Distributed Teams"
audience_description: "<p>Remote teams need intentional moments to connect in person. Our workshops create those magical moments where virtual colleagues become real friends and collaborators.</p>"
```

## Implementation Benefits

### For SEO:
- **Multiple targeted landing pages** for different keywords
- **Location-specific content** optimized for Honolulu searches
- **Niche-specific content** targeting different business types
- **Dynamic schema markup** for each page type

### For Business:
- **Higher conversion rates** with targeted messaging
- **Better lead qualification** through specific audience targeting
- **Easier content management** through Shopify admin
- **Rapid scaling** to new markets and niches

### For Content Management:
- **No coding required** for new pages
- **Consistent branding** across all pages
- **Easy A/B testing** of different approaches
- **Quick updates** across multiple pages

## Next Steps

1. **Create metaobject definitions** in Shopify admin
2. **Build dynamic section template** for team building pages
3. **Create initial content entries** for 4-6 different niches
4. **Set up page templates** that use the dynamic content
5. **Optimize for SEO** with dynamic schemas and meta tags
6. **Scale to additional niches** as needed

This system will allow you to dominate Honolulu team building searches across multiple business segments! 🚀

