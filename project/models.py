from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class BloodDonor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    bloodtype = db.Column(db.String(10), nullable=False)
    contact = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    travel_distance = db.Column(db.Integer, nullable=False)
    registration_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_available = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f'<BloodDonor {self.fullname} - {self.bloodtype}>'

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    submission_date = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Contact {self.name}>'