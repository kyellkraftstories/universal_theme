# Workshop Steps Metaobject Setup

This document explains how to add workshop steps fields to your Event metaobject to support the new dynamic "What you'll do" section.

## Required Metaobject Fields

Add these fields to your **Event** metaobject in Shopify Admin:

### Step 1 Fields
- **Field Name**: `step_1_image`
- **Field Type**: File (Image)
- **Description**: Image for workshop step 1

- **Field Name**: `step_1_title`
- **Field Type**: Single line text
- **Description**: Title for workshop step 1 (e.g., "Color samples & technique")

- **Field Name**: `step_1_description`
- **Field Type**: Multi-line text
- **Description**: Description for workshop step 1 (e.g., "We talk about how to achieve sample scarf surface textures and color harmonies. Students then stretch scarves on floating wood frames.")

### Step 2 Fields
- **Field Name**: `step_2_image`
- **Field Type**: File (Image)
- **Description**: Image for workshop step 2

- **Field Name**: `step_2_title`
- **Field Type**: Single line text
- **Description**: Title for workshop step 2 (e.g., "Choose colors")

- **Field Name**: `step_2_description`
- **Field Type**: Multi-line text
- **Description**: Description for workshop step 2 (e.g., "Select three colors from the color wheel.")

### Step 3 Fields
- **Field Name**: `step_3_image`
- **Field Type**: File (Image)
- **Description**: Image for workshop step 3

- **Field Name**: `step_3_title`
- **Field Type**: Single line text
- **Description**: Title for workshop step 3 (e.g., "Design your scarf")

- **Field Name**: `step_3_description`
- **Field Type**: Multi-line text
- **Description**: Description for workshop step 3 (e.g., "Draw thumbnails and discuss design samples.")

### Step 4 Fields (Optional)
- **Field Name**: `step_4_image`
- **Field Type**: File (Image)
- **Description**: Image for workshop step 4

- **Field Name**: `step_4_title`
- **Field Type**: Single line text
- **Description**: Title for workshop step 4 (e.g., "Mix colors - cmyk process")

- **Field Name**: `step_4_description`
- **Field Type**: Multi-line text
- **Description**: Description for workshop step 4 (e.g., "Get personal help mixing your 3 chosen colors.")

## How to Add Fields in Shopify Admin

1. Go to **Settings > Custom data**
2. Find your **Event** metaobject definition
3. Click **Edit** on the Event metaobject
4. Add each field listed above using the **Add field** button
5. Set the field type and name exactly as specified
6. Save the metaobject definition

## How to Use the Workshop Steps Feature

The workshop steps are now integrated directly into the **Dynamic Booking Form** section:

1. The "What you'll do" section appears automatically in product pages using the dynamic booking form
2. Steps display between the event description and event highlights for optimal user flow
3. For each event metaobject entry:
   - Upload images for each step
   - Add compelling titles for each step
   - Write clear descriptions explaining what participants will do

## Example Workshop Steps Content

### Turkish Mosaic Lamp Workshop
1. **Learn the technique** - Discover traditional Turkish mosaic art and select your color palette
2. **Design your pattern** - Sketch your unique design and choose glass pieces
3. **Create your lamp** - Apply glass pieces to create your beautiful mosaic lamp
4. **Finishing touches** - Add grout, polish, and prepare your lamp for home

### Terrarium Workshop
1. **Choose your container** - Select from various glass containers and learn about ecosystems
2. **Layer the foundation** - Add drainage, soil, and create the perfect growing environment
3. **Design and plant** - Arrange plants and decorative elements to create your mini garden

## Technical Notes

- Images are automatically optimized to 240x240px
- Section supports 3-4 steps (configurable)
- Mobile-responsive design with stacked layout
- Falls back gracefully if metaobject fields are missing
- Integrates with existing event metaobject structure

## Files Modified

- `sections/dynamic-booking-form.liquid` - Integrated workshop steps display
- This documentation file for setup instructions

The workshop steps automatically appear when using the dynamic booking form and will pull data from the event metaobject linked to each product via the `custom.event_handle` metafield.
