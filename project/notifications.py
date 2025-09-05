import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client
from config import Config
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class NotificationService:
    def __init__(self):
        self.config = Config()
        
    def send_email_notification(self, name, email, phone, message):
        """Send email notification about new contact form submission"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.config.MAIL_DEFAULT_SENDER
            msg['To'] = self.config.CONTACT_EMAIL
            msg['Subject'] = f"New Contact Form Submission from {name}"
            
            # Email body
            body = f"""
            New contact form submission received:
            
            Name: {name}
            Email: {email}
            Phone: {phone}
            Message: {message}
            
            Please respond to this inquiry as soon as possible.
            
            Best regards,
            Blood Donor Finder System
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            # Send email
            server = smtplib.SMTP(self.config.MAIL_SERVER, self.config.MAIL_PORT)
            server.starttls()
            server.login(self.config.MAIL_USERNAME, self.config.MAIL_PASSWORD)
            text = msg.as_string()
            server.sendmail(self.config.MAIL_DEFAULT_SENDER, self.config.CONTACT_EMAIL, text)
            server.quit()
            
            logger.info(f"Email notification sent successfully to {self.config.CONTACT_EMAIL}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email notification: {str(e)}")
            return False
    
    def send_sms_notification(self, name, email, phone, message):
        """Send SMS notification about new contact form submission"""
        try:
            if not all([self.config.TWILIO_ACCOUNT_SID, self.config.TWILIO_AUTH_TOKEN, self.config.TWILIO_PHONE_NUMBER]):
                logger.warning("Twilio credentials not configured. SMS notification skipped.")
                return False
                
            client = Client(self.config.TWILIO_ACCOUNT_SID, self.config.TWILIO_AUTH_TOKEN)
            
            sms_body = f"New contact form submission from {name} ({email}). Message: {message[:100]}..."
            
            message = client.messages.create(
                body=sms_body,
                from_=self.config.TWILIO_PHONE_NUMBER,
                to=self.config.CONTACT_PHONE
            )
            
            logger.info(f"SMS notification sent successfully to {self.config.CONTACT_PHONE}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send SMS notification: {str(e)}")
            return False
    
    def send_notifications(self, name, email, phone, message):
        """Send both email and SMS notifications"""
        email_sent = self.send_email_notification(name, email, phone, message)
        sms_sent = self.send_sms_notification(name, email, phone, message)
        
        return {
            'email_sent': email_sent,
            'sms_sent': sms_sent
        }
