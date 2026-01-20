from models import db


class Donor(db.Model):
    __tablename__ = "donors"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    blood_group = db.Column(db.String(10))
    health_status = db.Column(db.String(100))
    approved = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<Donor ID {self.id}>"
