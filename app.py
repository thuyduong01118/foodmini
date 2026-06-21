from flask import Flask, jsonify
from config import Config
from extensions import db
from flask_migrate import Migrate


# =========================
# CREATE APP
# =========================
app = Flask(__name__)
app.config.from_object(Config)

# =========================
# INIT DB
# =========================
db.init_app(app)

# =========================
# INIT MIGRATE (PHẢI SAU app + db)
# =========================
migrate = Migrate(app, db)

# =========================
# IMPORT MODELS
# =========================
from models.user_model import User
from models.category_model import Category
from models.restaurant_model import Restaurant
from models.food_model import Food
from models.cart_model import Cart
from models.order_model import Order
from models.order_item_model import OrderItem
from models.delivery_model import Delivery
from models.tracking_model import Tracking
from models.payment_model import Payment
from models.review_model import Review
from models.vendor_model import Vendor
# =========================
# IMPORT CONTROLLERS
# =========================

from controllers.user_controller import user_bp
from controllers.vendor_controller import vendor_bp
from controllers.shipper_controller import shipper_bp
from controllers.admin_controller import admin_bp







# =========================
# REGISTER BLUEPRINTS
# =========================
app.register_blueprint(user_bp)
app.register_blueprint(vendor_bp)
app.register_blueprint(shipper_bp)
app.register_blueprint(admin_bp)


# =========================
# CREATE TABLES
# =========================


# =========================
# HOME
# =========================

# =========================
# CREATE TEST USER
# =========================
@app.route("/create-user")
def create_user():

    user = User(
        fullname="Test User",
        email="test@gmail.com",
        password="123",
        role="user"
    )

    db.session.add(user)
    db.session.commit()

    return "User created"

# =========================
# TEST DB
# =========================
@app.route("/test-db")
def test_db():

    users = User.query.all()

    return jsonify([
        {
            "id": u.id,
            "fullname": u.fullname,
            "email": u.email,
            "role": u.role
        }
        for u in users
    ])

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)