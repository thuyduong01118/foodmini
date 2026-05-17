from extensions import db
from datetime import datetime

class Tracking(db.Model):
    __tablename__ = 'tracking_logs'

    id = db.Column(db.Integer, primary_key=True)

    delivery_id = db.Column(
        db.Integer,
        db.ForeignKey('deliveries.id'),
        nullable=False
    )

    latitude = db.Column(db.Float)

    longitude = db.Column(db.Float)

    building = db.Column(db.String(50))

    floor = db.Column(db.String(20))

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Tracking {self.id}>"