from extensions import db
from datetime import datetime, timezone

class Restaurant(db.Model):
    __tablename__ = "restaurants"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(255))
    address = db.Column(db.String(255))
    phone = db.Column(db.String(20))

    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    open_time = db.Column(db.Time)
    close_time = db.Column(db.Time)