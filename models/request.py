from models import db
from datetime import datetime


class MilkRequest(db.Model):
    __tablename__ = "milk_requests"

    id = db.Column(db.Integer, primary_key=True)
    hospital_name = db.Column(db.String(150), nullable=False)
    quantity_ml = db.Column(db.Integer, nullable=False)
    request_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default="Pending")

    def __repr__(self):
        return f"<Request {self.quantity_ml}ml>"
