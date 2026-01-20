from models import db
from datetime import date


class MilkBatch(db.Model):
    __tablename__ = "milk_batches"

    id = db.Column(db.Integer, primary_key=True)
    batch_code = db.Column(db.String(50), unique=True)
    quantity_ml = db.Column(db.Integer, nullable=False)
    pasteurized = db.Column(db.Boolean, default=False)
    expiry_date = db.Column(db.Date)
    available = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<MilkBatch {self.batch_code}>"
