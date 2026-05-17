from extensions import db
from datetime import datetime, timezone

class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)

    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)

    method = db.Column(db.String(50))   # cash, momo, card
    status = db.Column(db.String(50), default="pending")

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )