from models import db
from datetime import datetime


class Donation(db.Model):
    __tablename__ = "donations"

    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey("donors.id"))
    quantity_ml = db.Column(db.Integer, nullable=False)
    donation_date = db.Column(db.Date, default=datetime.utcnow)
    status = db.Column(db.String(20), default="Pending")

    def __repr__(self):
        return f"<Donation {self.quantity_ml}ml>"
