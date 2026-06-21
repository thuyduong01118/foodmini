from extensions import db
from datetime import datetime, timezone

class Order(db.Model):

    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)

    restaurant_id = db.Column(
        db.Integer,
        db.ForeignKey("restaurants.id")
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    shipper_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    total_price = db.Column(db.Float)

    delivery_address = db.Column(
        db.String(255)
    )

    payment_method = db.Column(
        db.String(50),
        default="COD"
    )

    status = db.Column(
        db.String(50),
        default="Pending"
    )

    items = db.relationship(
        "OrderItem",
        backref="order",
        lazy=True
    )
    created_at = db.Column( db.DateTime, default=lambda: datetime.now(timezone.utc) )
    