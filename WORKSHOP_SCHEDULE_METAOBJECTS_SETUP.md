# Workshop Schedule Metaobjects Setup Guide

## Overview
This guide explains how to set up **schedule metaobjects** in Shopify to manage workshop days and times. You'll be able to create reusable schedule patterns and reference them in your event metaobjects for flexible workshop scheduling.

## Benefits of This System

✅ **Flexible Scheduling** - Mix and match days/times (e.g., Mon/Wed/Fri at 10am and 5pm)
✅ **Reusable Patterns** - Create schedule templates and reuse across multiple workshops
✅ **Easy Management** - Update schedules in one place, changes reflect everywhere
✅ **Dynamic Display** - Show upcoming workshop dates automatically
✅ **Location-Specific** - Different schedules for NYC, Honolulu, Irvine, Virtual

## Required Metaobject Setup

### 1. Create Workshop Schedule Metaobject Definition

In **Shopify Admin → Settings → Custom Data → Metaobjects**:

**Create New Definition:**
- **Type**: `workshop_schedule`
- **Name**: `Workshop Schedule`
- **Access**: `Admin API`

### 2. Add These Fields to Workshop Schedule

#### Basic Schedule Info
```
schedule_name        | Text           | Schedule Name (e.g., "Weekday Evenings")
description          | Text           | Description (e.g., "Mon/Wed/Fri evenings")
location            | Single Line    | Location (nyc, honolulu, irvine, virtual)
timezone            | Single Line    | Timezone (America/New_York, Pacific/Honolulu, etc.)
active              | Boolean        | Is Schedule Active
```

#### Days of Week (Boolean Fields)
```
monday              | Boolean        | Monday Available
tuesday             | Boolean        | Tuesday Available  
wednesday           | Boolean        | Wednesday Available
thursday            | Boolean        | Thursday Available
friday              | Boolean        | Friday Available
saturday            | Boolean        | Saturday Available
sunday              | Boolean        | Sunday Available
```

#### Time Slots (Text Fields - Multiple Values Possible)
```
morning_times       | Text           | Morning Times (e.g., "9:00 AM, 10:00 AM, 11:00 AM")
afternoon_times     | Text           | Afternoon Times (e.g., "1:00 PM, 2:00 PM, 3:00 PM")
evening_times       | Text           | Evening Times (e.g., "5:00 PM, 6:00 PM, 7:00 PM")
```

#### Advanced Options
```
duration_minutes    | Number         | Workshop Duration in Minutes (default: 120)
max_capacity        | Number         | Maximum Participants per Session
booking_lead_days   | Number         | Minimum Days to Book in Advance (default: 1)
seasonal_start      | Date           | Season Start Date (optional)
seasonal_end        | Date           | Season End Date (optional)
```

## Example Schedule Metaobjects

### NYC Weekday Evenings (`workshop_schedule.nyc_weekday_evenings`)

```yaml
# Basic Info
schedule_name: "NYC Weekday Evenings"
description: "Monday, Wednesday, Friday evening sessions in Manhattan"
location: "nyc"
timezone: "America/New_York"
active: true

# Days
monday: true
tuesday: false
wednesday: true
thursday: false
friday: true
saturday: false
sunday: false

# Times
morning_times: ""
afternoon_times: ""
evening_times: "5:00 PM, 6:30 PM, 8:00 PM"

# Options
duration_minutes: 120
max_capacity: 12
booking_lead_days: 2
```

### Honolulu Weekend Sessions (`workshop_schedule.honolulu_weekends`)

```yaml
# Basic Info
schedule_name: "Honolulu Weekend Sessions"
description: "Saturday and Sunday workshops in Honolulu"
location: "honolulu"
timezone: "Pacific/Honolulu"
active: true

# Days
monday: false
tuesday: false
wednesday: false
thursday: false
friday: false
saturday: true
sunday: true

# Times
morning_times: "10:00 AM, 11:30 AM"
afternoon_times: "1:00 PM, 2:30 PM"
evening_times: "5:00 PM"

# Options
duration_minutes: 120
max_capacity: 8
booking_lead_days: 1
```

### Virtual Flexible Schedule (`workshop_schedule.virtual_flexible`)

```yaml
# Basic Info
schedule_name: "Virtual Flexible Schedule"
description: "Multiple times throughout the week for global participants"
location: "virtual"
timezone: "America/Los_Angeles"
active: true

# Days
monday: true
tuesday: true
wednesday: true
thursday: true
friday: true
saturday: true
sunday: false

# Times
morning_times: "9:00 AM, 10:30 AM"
afternoon_times: "12:00 PM, 1:30 PM, 3:00 PM"
evening_times: "5:00 PM, 6:30 PM, 8:00 PM"

# Options
duration_minutes: 90
max_capacity: 15
booking_lead_days: 1
```

### Irvine Business Hours (`workshop_schedule.irvine_business`)

```yaml
# Basic Info
schedule_name: "Irvine Business Hours"
description: "Tuesday through Thursday business hour sessions"
location: "irvine"
timezone: "America/Los_Angeles"
active: true

# Days
monday: false
tuesday: true
wednesday: true
thursday: true
friday: false
saturday: false
sunday: false

# Times
morning_times: "10:00 AM, 11:00 AM"
afternoon_times: "2:00 PM, 3:00 PM"
evening_times: ""

# Options
duration_minutes: 120
max_capacity: 10
booking_lead_days: 2
```

## 3. Update Event Metaobject to Reference Schedules

### Add Schedule Reference Field to Existing Event Metaobject

Add this field to your existing `event` metaobject:

```
workshop_schedules   | References     | Workshop Schedules (reference workshop_schedule)
```

**Settings:**
- **Multiple values**: `Yes` (allow multiple schedule references)
- **Required**: `No` (some events might have custom scheduling)

## 4. Example Event with Schedule References

### Turkish Mosaic Lamp Event (`event.turkish_mosaic_lamp_nyc`)

```yaml
# Existing event fields...
event_title: "Turkish Mosaic Lamp Workshop"
event_type: "nyc"
# ... other existing fields ...

# NEW: Schedule References
workshop_schedules: [
  nyc_weekday_evenings,
  nyc_weekend_mornings
]
```

## 5. Liquid Code to Display Upcoming Dates

### Template Code for Displaying Next Available Sessions

```liquid
{% comment %}
  Display upcoming workshop sessions based on schedule metaobjects
  Usage: {% render 'upcoming-workshop-sessions', event: event, limit: 5 %}
{% endcomment %}

{%- assign today = 'now' | date: '%s' -%}
{%- assign upcoming_sessions = '' | split: ',' -%}
{%- assign sessions_found = 0 -%}

{%- for schedule_ref in event.workshop_schedules.value -%}
  {%- assign schedule = schedule_ref -%}
  
  {%- if schedule.active.value == true -%}
    {%- comment %} Check next 30 days for available sessions {%- endcomment -%}
    {%- for day_offset in (1..30) -%}
      {%- if sessions_found >= limit -%}
        {%- break -%}
      {%- endif -%}
      
      {%- assign check_date = today | plus: day_offset | times: 86400 -%}
      {%- assign day_name = check_date | date: '%A' | downcase -%}
      {%- assign is_available = false -%}
      
      {%- comment %} Check if this day is available in schedule {%- endcomment -%}
      {%- case day_name -%}
        {%- when 'monday' -%}
          {%- assign is_available = schedule.monday.value -%}
        {%- when 'tuesday' -%}
          {%- assign is_available = schedule.tuesday.value -%}
        {%- when 'wednesday' -%}
          {%- assign is_available = schedule.wednesday.value -%}
        {%- when 'thursday' -%}
          {%- assign is_available = schedule.thursday.value -%}
        {%- when 'friday' -%}
          {%- assign is_available = schedule.friday.value -%}
        {%- when 'saturday' -%}
          {%- assign is_available = schedule.saturday.value -%}
        {%- when 'sunday' -%}
          {%- assign is_available = schedule.sunday.value -%}
      {%- endcase -%}
      
      {%- if is_available -%}
        {%- assign date_formatted = check_date | date: '%B %d, %Y' -%}
        {%- assign day_formatted = check_date | date: '%A' -%}
        
        {%- comment %} Add available times for this day {%- endcomment -%}
        {%- assign all_times = '' | split: ',' -%}
        
        {%- if schedule.morning_times.value != blank -%}
          {%- assign morning_array = schedule.morning_times.value | split: ', ' -%}
          {%- assign all_times = all_times | concat: morning_array -%}
        {%- endif -%}
        
        {%- if schedule.afternoon_times.value != blank -%}
          {%- assign afternoon_array = schedule.afternoon_times.value | split: ', ' -%}
          {%- assign all_times = all_times | concat: afternoon_array -%}
        {%- endif -%}
        
        {%- if schedule.evening_times.value != blank -%}
          {%- assign evening_array = schedule.evening_times.value | split: ', ' -%}
          {%- assign all_times = all_times | concat: evening_array -%}
        {%- endif -%}
        
        {%- for time in all_times -%}
          {%- if sessions_found >= limit -%}
            {%- break -%}
          {%- endif -%}
          
          {%- assign session_data = day_formatted | append: ', ' | append: date_formatted | append: ' at ' | append: time -%}
          {%- assign upcoming_sessions = upcoming_sessions | append: session_data -%}
          {%- assign sessions_found = sessions_found | plus: 1 -%}
          
          {%- unless forloop.last or sessions_found >= limit -%}
            {%- assign upcoming_sessions = upcoming_sessions | append: '|' -%}
          {%- endunless -%}
        {%- endfor -%}
      {%- endif -%}
    {%- endfor -%}
  {%- endif -%}
{%- endfor -%}

{%- comment %} Display the sessions {%- endcomment -%}
{%- if upcoming_sessions != blank -%}
  <div class="upcoming-sessions">
    <h4>Upcoming Sessions:</h4>
    <ul>
      {%- assign sessions_array = upcoming_sessions | split: '|' -%}
      {%- for session in sessions_array -%}
        <li>{{ session }}</li>
      {%- endfor -%}
    </ul>
  </div>
{%- endif -%}
```

## 6. Admin Workflow

### Creating a New Workshop Schedule

1. **Go to**: Shopify Admin → Content → Metaobjects → Workshop Schedule
2. **Click**: "Add entry"
3. **Fill out**:
   - Schedule name and description
   - Select location and timezone
   - Check days available (Mon, Tue, Wed, etc.)
   - Enter times for morning/afternoon/evening
   - Set capacity and booking requirements
4. **Save** the schedule

### Assigning Schedules to Events

1. **Go to**: Shopify Admin → Content → Metaobjects → Event
2. **Edit** your workshop event
3. **Workshop Schedules field**: Select one or more schedule metaobjects
4. **Save** the event

## 7. Benefits and Use Cases

### Multiple Schedules Per Event
```yaml
# Example: Turkish Mosaic Lamp available on multiple schedules
workshop_schedules: [
  nyc_weekday_evenings,    # Mon/Wed/Fri 5-8pm
  nyc_weekend_mornings,    # Sat/Sun 10am-1pm  
  nyc_corporate_hours      # Tue/Thu 2-5pm
]
```

### Location-Specific Scheduling
- **NYC**: Weekday evenings + weekend mornings
- **Honolulu**: Flexible tourist-friendly times
- **Irvine**: Business hours focus
- **Virtual**: Global timezone coverage

### Seasonal Adjustments
- Set `seasonal_start` and `seasonal_end` dates
- Create holiday schedules
- Temporary schedule modifications

## 8. Display Examples

### Workshop Card with Next Available Date
```liquid
{%- render 'upcoming-workshop-sessions', event: product.metafields.custom.event_handle.value, limit: 1 -%}
```

### Full Schedule Display
```liquid
{%- render 'upcoming-workshop-sessions', event: product.metafields.custom.event_handle.value, limit: 10 -%}
```

### Location-Filtered Sessions
```liquid
{%- render 'upcoming-workshop-sessions', event: product.metafields.custom.event_handle.value, location: 'nyc', limit: 5 -%}
```

This system gives you complete control over workshop scheduling while maintaining flexibility for future changes and different location requirements.
