from extensions import db

class FoodDaily(db.Model):

    __tablename__ = "fooddaily"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    food_id = db.Column(
        db.Integer,
        db.ForeignKey("foods.id"),
        nullable=False
    )

    inventory_date = db.Column(
        db.Date,
        nullable=False
    )

    quantity = db.Column(
        db.Integer,
        default=0
    )

    remaining = db.Column(
        db.Integer,
        default=0
    )

    is_available = db.Column(
        db.Boolean,
        default=True
    )