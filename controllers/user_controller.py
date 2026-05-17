from flask import Blueprint, render_template, request, jsonify
from extensions import db

from models.food_model import Food
from models.category_model import Category
from models.order_model import Order
from models.order_item_model import OrderItem

from services.user_service import register_user  # ⭐ THÊM
from flask import session
from werkzeug.security import check_password_hash
from models.user_model import User
# =========================
# BLUEPRINT
# =========================
user_bp = Blueprint('user', __name__)

# =========================
# TRANG CHỦ (/)
# =========================
@user_bp.route("/")
def home():
    foods = Food.query.limit(8).all()
    categories = Category.query.all()

    return render_template(
        "user/home.html",
        foods=foods,
        categories=categories
    )

# =========================
# DANH SÁCH MÓN ĂN (/foods)
# =========================
@user_bp.route("/foods")
def foods():
    foods = Food.query.all()

    return render_template(
        "user/foods.html",
        foods=foods
    )

# =========================
# REGISTER API (/register) ⭐ LEVEL 2
# =========================
@user_bp.route("/register", methods=["GET", "POST"])
def register():

    # GET
    if request.method == "GET":

        return render_template(
            "user/register.html"
        )

    # POST
    data = request.get_json()

    if not data:

        return jsonify({
            "message": "Không có dữ liệu"
        }), 400

    result = register_user(

        data.get("name"),

        data.get("email"),

        data.get("phone"),

        data.get("address"),

        data.get("password")
    )

    if result == "EMAIL_EXISTS":

        return jsonify({
            "message": "Email đã tồn tại"
        }), 400

    return jsonify({
        "message": "Đăng ký thành công"
    }), 201

# =========================
# SIGN IN PAGE (/signin)
# =========================
@user_bp.route("/signin")
def signin_page():

    return render_template(
        "user/signin.html"
    )


# =========================
# SIGN IN API (/signin-user)
# =========================
@user_bp.route("/signin-user", methods=["POST"])
def signin_user():

    data = request.get_json()

    phone = data.get("phone")
    password = data.get("password")

    # tìm user theo phone
    user = User.query.filter_by(phone=phone).first()

    if not user:

        return jsonify({
            "message": "Không tìm thấy tài khoản"
        }), 404

    # check password
    if not check_password_hash(user.password, password):

        return jsonify({
            "message": "Sai mật khẩu"
        }), 400

    # LOGIN SUCCESS
    session["user_id"] = user.id
    session["user_name"] = user.fullname

    return jsonify({
        "message": "Đăng nhập thành công"
    }), 200

# =========================
# LOGOUT (/logout)
# =========================
@user_bp.route("/logout")
def logout():

    session.clear()

    return render_template(
        "user/home.html"
    )


# =========================
# TẠO ORDER TEST (/create-order)
# =========================
@user_bp.route("/create-order")
def create_order():

    order = Order(
        user_id=1,
        total_price=50000,
        status='Pending',
        delivery_address='KTX'
    )

    db.session.add(order)
    db.session.commit()

    item = OrderItem(
        order_id=order.id,
        food_id=1,
        quantity=2,
        price=25000
    )

    db.session.add(item)
    db.session.commit()

    return "Order created"