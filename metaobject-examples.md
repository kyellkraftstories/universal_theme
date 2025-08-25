# 🗓️ Workshop Schedule Metaobject Examples

## Your Metaobject Fields:
- **Workshop Days** (`event.workshop_days`) - Multi-select or Text
- **Workshop Time** (`event.workshop_time`) - Text  
- **Time Zone** (`event.time_zone`) - Select

---

## 📝 How to Fill Out Your Examples:

### 1. Turkish Mosaic Lamp Workshop
```
Workshop Days: "Tuesday to Sunday"
Workshop Time: "11:30am and 5pm"
Time Zone: "EST"
```

### 2. Candle Making
```
Workshop Days: "Friday and Tuesday"
Workshop Time: "4pm"
Time Zone: "EST"
```

### 3. Hand Lettering
```
Workshop Days: "Friday"
Workshop Time: "2:30pm"
Time Zone: "EST"
```

---

## 🎯 All Supported Formats:

### Day Formats:
- **Single Day**: `"Friday"`
- **Multiple Days**: `"Friday and Tuesday"` or `"Monday, Wednesday, Friday"`
- **Day Range**: `"Tuesday to Sunday"` or `"Monday to Friday"`

### Time Formats:
- **Single Time**: `"4pm"` or `"2:30pm"`
- **Multiple Times**: `"11:30am and 5pm"` or `"10am, 2pm, 6pm"`

### Time Zones:
- `"EST"` (Eastern)
- `"PST"` (Pacific) 
- `"CST"` (Central)
- `"HST"` (Hawaii)

---

## 🔧 Usage in Templates:

```liquid
<!-- Single workshop -->
{% assign workshop = shop.metaobjects.events['turkish-mosaic-lamp'] %}
{% render 'workshop-schedule-metaobject', event_metaobject: workshop %}

<!-- Loop through all workshops -->
{% for workshop in shop.metaobjects.events.values %}
  {% render 'workshop-schedule-metaobject', event_metaobject: workshop %}
{% endfor %}

<!-- In collection pages -->
{% for product in collection.products %}
  {% if product.metafields.custom.event_reference %}
    {% assign workshop = product.metafields.custom.event_reference %}
    {% render 'workshop-schedule-metaobject', event_metaobject: workshop %}
  {% endif %}
{% endfor %}
```

---

## 🎨 What It Displays:

For **Turkish Mosaic Lamp Workshop**:
```
🎨 Turkish Mosaic Lamp Workshop
📅 Tuesday to Sunday  🕐 11:30am and 5pm  🌍 EST

Next Available Sessions:
┌─────────────────────────────────────┐
│ December 17, 2024 at 11:30am [Book Now] │
│ December 17, 2024 at 5pm     [Book Now] │
│ December 18, 2024 at 11:30am [Book Now] │
│ December 18, 2024 at 5pm     [Book Now] │
└─────────────────────────────────────┘
```

---

## 🚀 Quick Setup:

1. **Create your metaobjects** with the schedule fields
2. **Fill in the workshop schedules** using the formats above
3. **Add to your templates**: `{% render 'workshop-schedule-metaobject', event_metaobject: your_workshop %}`
4. **Style as needed** - the snippet includes responsive CSS

The system automatically calculates the next 10 upcoming dates based on your schedule!
