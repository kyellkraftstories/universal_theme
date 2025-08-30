# Customer Segmentation Guide for KraftStories

## 📊 How to Create Customer Segments

### **1. Shopify Email/Klaviyo Segmentation**

#### **Location-Based Segments**
Your newsletter forms now automatically tag customers. Create these segments:

**🌺 Honolulu Customers**
```
Condition: Customer tagged with "newsletter-honolulu"
Uses: Local Hawaii promotions, island-themed workshops
```

**🗽 NYC Customers**
```
Condition: Customer tagged with "newsletter-nyc"  
Uses: Corporate packages, urban lifestyle content
```

**🌴 California Customers**
```
Condition: Customer tagged with "newsletter-irvine" OR "newsletter-california"
Uses: Family events, West Coast promotions
```

**💻 Virtual Customers**
```
Condition: Customer tagged with "newsletter-virtual"
Uses: Online workshops, remote team building
```

#### **Behavioral Segments**
**High-Value Customers**
```
Conditions: 
- Total spent > $200 over lifetime
- Or purchased 3+ times
- Or average order value > $75
```

**Workshop Enthusiasts**
```
Conditions:
- Purchased in last 90 days
- Opened last 3 newsletters
- Clicked workshop links
```

**Corporate Clients**
```
Conditions:
- Tagged with "newsletter-team-building"
- Or email contains company domains (@company.com)
- Or purchased team building packages
```

### **2. Shopify Admin Segmentation**

#### **Go to: Customers > Segments**

**Step 1: Create New Segment**
1. Click "Create segment"
2. Name your segment (e.g., "Honolulu Newsletter Subscribers")
3. Set conditions

**Step 2: Set Conditions**
- **Tags contain**: "newsletter-honolulu"
- **AND/OR** additional conditions
- **Location**: City equals "Honolulu"

**Step 3: Save & Use**
- Save segment
- Use for targeted email campaigns
- Export for external tools

### **3. Email Platform Setup**

#### **Shopify Email**
1. **Navigate to**: Marketing > Email marketing
2. **Create Campaign**: Choose your segment
3. **Content**: Location-specific offers
4. **Schedule**: Best times per location

#### **Klaviyo Integration**
```javascript
// Auto-sync customer tags to Klaviyo
klaviyo.identify({
  $email: customer.email,
  location_interest: 'honolulu',
  newsletter_source: 'website_collection_page'
});
```

#### **Mailchimp Integration**
1. **Connect Shopify** to Mailchimp
2. **Sync Tags** as Mailchimp tags
3. **Create Audiences** based on location tags
4. **Automation** flows per segment

### **4. Advanced Segmentation Strategies**

#### **RFM Analysis (Recency, Frequency, Monetary)**
**Champions** (Best customers)
```
- Purchased recently (last 30 days)
- High frequency (3+ purchases)  
- High monetary value ($150+ lifetime)
```

**Potential Loyalists**
```
- Recent customers (last 60 days)
- Medium frequency (2 purchases)
- Medium value ($75+ lifetime)
```

**At-Risk Customers**
```
- Haven't purchased in 180+ days
- Previously high value
- Haven't opened emails in 90 days
```

#### **Lifecycle Segments**
**New Subscribers** (0-30 days)
- Welcome email series
- Introduction to workshop types
- First-time customer discount

**Active Customers** (monthly engagement)
- Regular workshop announcements
- Member exclusive previews
- Loyalty rewards

**VIP Customers** (high engagement + spend)
- Early access to new workshops
- Personal workshop recommendations
- Exclusive corporate packages

### **5. Creating Segments in Different Platforms**

#### **Shopify Email**
```
Segment Name: "Honolulu Workshop Enthusiasts"
Conditions:
- Customer tagged with "newsletter-honolulu"
- AND purchased in last 90 days
- AND total spent > $50
```

#### **Klaviyo**
```javascript
// API call to create segment
{
  "type": "segment",
  "attributes": {
    "name": "NYC Corporate Clients",
    "definition": {
      "condition_groups": [{
        "conditions": [{
          "field": "tags",
          "operator": "contains",
          "value": "newsletter-nyc"
        }]
      }]
    }
  }
}
```

#### **Google Analytics 4**
```javascript
// Custom audience creation
gtag('config', 'GA_MEASUREMENT_ID', {
  custom_map: {
    'location_interest': 'location_interest',
    'workshop_type': 'workshop_type'
  }
});
```

### **6. Segment-Specific Campaign Ideas**

#### **🌺 Honolulu Segment**
- "Aloha! New Hawaiian-Inspired Workshops"
- "Island Craft Techniques Workshop"
- "Local Artist Collaboration Events"
- "Tourist-Friendly Weekend Classes"

#### **🗽 NYC Segment**  
- "Lunch Break Creative Sessions"
- "After-Work Team Building"
- "Corporate Holiday Parties"
- "Urban Craft Trends"

#### **🌴 California Segment**
- "Family Craft Weekends"
- "California Lifestyle Workshops"
- "Beach-Inspired Projects"
- "Eco-Friendly Crafting"

#### **💻 Virtual Segment**
- "Work-From-Home Craft Breaks"
- "Global Team Building Sessions"
- "DIY Kit Delivery Programs"
- "Virtual Date Night Crafts"

### **7. Automation Setup**

#### **Welcome Series by Location**
**Trigger**: Customer tagged with location
**Email 1** (Day 0): Welcome + location info
**Email 2** (Day 3): Workshop types in their area
**Email 3** (Day 7): Special offer for first booking

#### **Re-engagement Campaign**
**Trigger**: No email opens in 90 days
**Email 1**: "We miss you" with local workshop highlights
**Email 2**: Special discount for their location
**Email 3**: Feedback request + final offer

### **8. Performance Tracking**

#### **Key Metrics by Segment**
- **Open Rate**: Should be 25-35% for targeted segments
- **Click Rate**: 3-8% for location-relevant content
- **Conversion Rate**: 2-5% from email to booking
- **Revenue per Segment**: Track lifetime value

#### **A/B Testing Ideas**
- **Subject Lines**: Location-specific vs. generic
- **Send Times**: Different time zones for different locations
- **Content**: Workshop types vs. community focus
- **CTAs**: "Book Now" vs. "Learn More"

### **9. Tools & Integrations**

#### **Customer Data Platforms**
- **Segment.com**: Unified customer data
- **Klaviyo**: Advanced email automation
- **HubSpot**: CRM with email marketing
- **Mailchimp**: Simple automation flows

#### **Analytics Tools**
- **Google Analytics 4**: Custom audiences
- **Shopify Analytics**: Customer insights
- **Klaviyo Analytics**: Email performance
- **Facebook Pixel**: Lookalike audiences

### **10. GDPR & Privacy Compliance**

#### **Data Collection Consent**
- ✅ Clear opt-in checkboxes
- ✅ Purpose specification (newsletter, promotions)
- ✅ Easy unsubscribe options
- ✅ Data retention policies

#### **Segment Management**
- Allow customers to update preferences
- Provide data download/deletion
- Honor unsubscribe requests within 24 hours
- Regular data cleanup (inactive 2+ years)

## 🎯 Getting Started Checklist

### Week 1: Foundation
- [ ] Set up basic location segments in your email platform
- [ ] Test newsletter tagging system
- [ ] Create first location-specific campaign
- [ ] Track signup sources

### Week 2: Content
- [ ] Develop location-specific email templates
- [ ] Create welcome series for each segment
- [ ] Plan monthly campaign calendar
- [ ] Set up basic automations

### Week 3: Optimization
- [ ] Analyze segment performance
- [ ] A/B test subject lines
- [ ] Refine targeting criteria
- [ ] Add behavioral triggers

### Week 4: Scale
- [ ] Create advanced segments (RFM analysis)
- [ ] Set up cross-platform integrations
- [ ] Launch re-engagement campaigns
- [ ] Plan seasonal segment strategies

With this segmentation strategy, you'll be able to send highly targeted, relevant content that resonates with each customer's specific interests and location!
