from extensions import db
from datetime import datetime, timezone

class Delivery(db.Model):
    __tablename__ = "deliveries"

    id = db.Column(db.Integer, primary_key=True)

    order_id = db.Column(db.Integer, db.ForeignKey("orders.id"))
    shipper_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    status = db.Column(db.String(50), default="Waiting")
    location = db.Column(db.String(255))

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )