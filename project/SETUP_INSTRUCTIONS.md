# Blood Donor Finder - Setup Instructions

## Email and SMS Notifications Setup

### 1. Email Configuration

To enable email notifications, you need to set up Gmail App Password:

1. Go to your Google Account settings
2. Enable 2-Factor Authentication
3. Generate an App Password for this application
4. Create a `.env` file in your project root with:

```
EMAIL_USER=nikhithap199@gmail.com
EMAIL_PASSWORD=your_gmail_app_password_here
```

### 2. SMS Configuration (Optional)

For SMS notifications via Twilio:

1. Sign up for a Twilio account at https://www.twilio.com
2. Get your Account SID, Auth Token, and Phone Number
3. Add to your `.env` file:

```
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

## Features

- ✅ Contact form submissions are saved to database
- ✅ Email notifications sent to nikhithap199@gmail.com
- ✅ SMS notifications sent to +919908467490 (if Twilio configured)
- ✅ Success messages show notification status
- ✅ Error handling for failed notifications

## Contact Information

- **Email**: nikhithap199@gmail.com
- **Phone**: +91 9908467490
- **Address**: Kakinada, India
