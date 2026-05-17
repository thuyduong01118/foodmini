from flask import Blueprint
from extensions import db

from models.restaurant_model import Restaurant
from models.food_model import Food

vendor_bp = Blueprint('vendor', __name__)

# =========================
# CREATE RESTAURANT (FIXED)
# =========================
@vendor_bp.route('/create-restaurant')
def create_restaurant():

    restaurant = Restaurant(
        owner_id=1,
        name="Food Mini",
        address="KTX Area",
        phone="0123456789"
    )

    db.session.add(restaurant)
    db.session.commit()

    return "Restaurant created"

# =========================
# CREATE FOOD (FIXED)
# =========================
@vendor_bp.route('/create-food')
def create_food():

    food = Food(
        restaurant_id=1,
        category_id=1,
        name="Trà Sữa",
        description="Trà sữa ngon",
        price=25000,
        stock=100,
        image="trasua.jpg",
        status="available"
    )

    db.session.add(food)
    db.session.commit()

    return "Food created"