from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, BloodDonor, Contact
from config import Config
from notifications import NotificationService
import logging

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Initialize notification service
notification_service = NotificationService()

# Set up logging
logging.basicConfig(level=logging.INFO)

# Routes
@app.route("/")
def home():
    return render_template("homepage.html")

@app.route("/about")
def about():
    return render_template("aboutpage.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form['fullname']
        bloodtype = request.form['bloodtype']
        contact = request.form['contact']
        city = request.form['city']
        travel_distance = request.form['travel']

        # Save to database
        new_donor = BloodDonor(
            fullname=fullname,
            bloodtype=bloodtype,
            contact=contact,
            city=city,
            travel_distance=int(travel_distance)
        )
        db.session.add(new_donor)
        db.session.commit()

        flash("Registration successful! Thank you for registering as a blood donor.", "success")
        return redirect(url_for("register"))
    
    return render_template("registerpage.html")

@app.route("/signin")
def signin():
    return render_template("signinpage.html")

@app.route("/contact")
def contact_page():
    return render_template("contactpage.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    message = request.form['message']

    try:
        # Save to database
        new_contact = Contact(name=name, email=email, phone=phone, message=message)
        db.session.add(new_contact)
        db.session.commit()

        # Send notifications
        notification_result = notification_service.send_notifications(name, email, phone, message)
        
        # Prepare success message based on notification results
        success_message = "Message successfully sent!"
        if notification_result['email_sent']:
            success_message += " Email notification sent."
        if notification_result['sms_sent']:
            success_message += " SMS notification sent."
        if not notification_result['email_sent'] and not notification_result['sms_sent']:
            success_message += " (Note: Notifications may not be configured properly)"

        flash(success_message, "success")
        
    except Exception as e:
        flash("Error occurred while processing your message. Please try again.", "error")
        app.logger.error(f"Contact form error: {str(e)}")

    return redirect(url_for("contact_page"))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Creates the contacts.db file
    app.run(debug=True)