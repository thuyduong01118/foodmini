from extensions import db
from datetime import datetime, timezone

class Food(db.Model):
    __tablename__ = "foods"

    id = db.Column(db.Integer, primary_key=True)
    inventories = db.relationship("FoodDaily",backref="food",lazy=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    image = db.Column(db.String(255))
    status = db.Column(db.String(50), default="available")
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))
    restaurant_id = db.Column(db.Integer, db.ForeignKey("restaurants.id"))
    restaurant = db.relationship("Restaurant", backref="foods")
    