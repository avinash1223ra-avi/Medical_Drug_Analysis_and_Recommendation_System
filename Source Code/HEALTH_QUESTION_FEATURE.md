# Health Question Smart Routing System

## Overview
The "Ask Health Expert" form now includes intelligent routing that redirects users to the appropriate communication channel based on their urgency preference.

## Features

### 1. Email Response (Default)
- **Use Case**: Non-urgent health questions
- **Behavior**: 
  - Opens user's default email client (Gmail, Outlook, etc.)
  - Pre-fills recipient: `avinashchowdary1223ra@gmail.com`
  - Pre-fills subject: "Health Question from [Name] - [Category]"
  - Pre-fills body with all patient information and question details
  - User can review and send directly from their email client

### 2. Phone Call (Normal Priority)
- **Use Case**: Questions requiring phone consultation
- **Behavior**:
  - Opens WhatsApp Web/App with pre-filled message
  - Sends to: `+91-9515222383`
  - Message includes patient details and "Normal Priority" tag
  - Expert will call back within 2-4 hours
  - Message format: Professional consultation request

### 3. Urgent (Critical Priority)
- **Use Case**: Critical health situations requiring immediate attention
- **Behavior**:
  - Shows confirmation dialog with emergency warning
  - Opens WhatsApp Web/App with pre-filled URGENT message
  - Sends to: `+91-9515222383`
  - Message includes:
    - 🚨 URGENT/CRITICAL alert emojis
    - "IMMEDIATE ATTENTION REQUIRED" header
    - Patient details
    - Emergency response time: 30-60 minutes
    - Warning to call 108/112 for life-threatening emergencies

## Form Fields
- **Name** (required)
- **Email** (required)
- **Phone** (required)
- **Category** (required): General Health, Medication, Nutrition, Exercise, Mental Health, etc.
- **Question** (required): Detailed health question
- **Additional Information** (optional): Extra context
- **Response Preference** (required): Email / Phone / Urgent

## User Experience Flow

### Email Response Selected
1. User fills form and clicks "Ask Health Expert"
2. Alert: "✓ Redirecting to your email client..."
3. Default email client opens with pre-filled message
4. User reviews and clicks Send
5. Email goes directly to: avinashchowdary1223ra@gmail.com

### Phone Call Selected
1. User fills form and clicks "Ask Health Expert"
2. Alert: "📞 Redirecting to WhatsApp..."
3. WhatsApp opens in new tab with pre-filled message
4. User clicks Send in WhatsApp
5. Message goes to: +91-9515222383
6. Expert calls back within 2-4 hours

### Urgent Selected
1. User fills form and clicks "Ask Health Expert"
2. Confirmation dialog appears:
   ```
   🚨 URGENT REQUEST 🚨
   
   You are about to send an URGENT health concern marked as CRITICAL.
   
   This will notify our medical expert immediately for emergency 
   response within 30-60 minutes.
   
   ⚠️ IMPORTANT: If this is a life-threatening emergency, 
   please call emergency services immediately: 108 or 112
   
   Do you want to proceed?
   ```
3. If user confirms, WhatsApp opens with URGENT message
4. Message includes 🚨 emojis and CRITICAL ALERT formatting
5. Expert responds within 30-60 minutes

## Message Formats

### Email Format
```
Health Question from AI MediCare Pharmacy
==========================================

Patient Information:
- Name: [Name]
- Email: [Email]
- Phone: [Phone]
- Category: [Category]

Question:
[Question text]

Additional Information:
[Additional info or "None provided"]

==========================================
Please respond as soon as possible.
```

### WhatsApp Normal Priority Format
```
🏥 *Health Consultation Request*

*Patient Information:*
Name: [Name]
Email: [Email]
Phone: [Phone]
Category: [Category]

*Question:*
[Question text]

*Additional Information:*
[Additional info or "None provided"]

_Please call me back for consultation. Normal priority._
```

### WhatsApp Urgent Format
```
🚨 *URGENT - CRITICAL HEALTH SITUATION* 🚨

⚠️ *IMMEDIATE ATTENTION REQUIRED* ⚠️

*Patient Information:*
Name: [Name]
Email: [Email]
Phone: [Phone]
Category: [Category]

*URGENT Question:*
[Question text]

*Additional Information:*
[Additional info or "None provided"]

🚨 *This is a critical situation. Please respond within 30-60 minutes.*

_If this is life-threatening, please call emergency services (108/112) immediately!_
```

## Technical Implementation

### Frontend Only
- No backend processing required
- Pure JavaScript redirect implementation
- Uses `mailto:` protocol for email
- Uses `https://wa.me/` API for WhatsApp
- URL encoding for special characters

### Protocols Used
- **Email**: `mailto:avinashchowdary1223ra@gmail.com?subject=...&body=...`
- **WhatsApp**: `https://wa.me/919515222383?text=...`

## Browser Compatibility
- **Email**: Works on all browsers with default email client configured
- **WhatsApp**: 
  - Desktop: Opens WhatsApp Web
  - Mobile: Opens WhatsApp App
  - Requires WhatsApp to be installed

## Access
- URL: http://127.0.0.1:8000/health-tips/
- Navigation: Home → Health Education → Health Tips

## Testing
1. Navigate to Health Tips page
2. Fill out the form with test data
3. Try each response preference:
   - **Email**: Verify email client opens with pre-filled data
   - **Phone**: Verify WhatsApp opens with normal message
   - **Urgent**: Verify confirmation dialog, then WhatsApp opens with urgent message
4. Check message formatting in each channel

## Advantages
✅ No backend email configuration needed
✅ User can review message before sending
✅ Direct communication channel
✅ Works on all devices
✅ No email delivery issues
✅ Instant WhatsApp notifications
✅ User's own email/WhatsApp account used (more trustworthy)

## Notes
- Users must have email client configured for email option
- Users must have WhatsApp installed for phone/urgent options
- WhatsApp Web requires phone to be connected
- All messages are sent directly from user's device
