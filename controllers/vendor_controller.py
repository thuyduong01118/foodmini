from flask import Blueprint
from extensions import db
from flask import render_template
from flask import Blueprint, render_template, request, jsonify

from services.vendor_register_service import register_vendor
from models.restaurant_model import Restaurant
from models.food_model import Food
import traceback
from models.user_model import User
from werkzeug.security import check_password_hash
from flask import request, render_template, redirect, url_for
from flask import session
from models.order_model import Order
from models.order_item_model import OrderItem
from models.category_model import Category
import os
from werkzeug.utils import secure_filename
from models.food_daily_model import FoodDaily
from datetime import date
from sqlalchemy import func
from datetime import date, timedelta


vendor_bp = Blueprint('vendor', __name__)

# ======================
# HOME
# ======================
@vendor_bp.route("/vendor/home")
def vendor_home():
    return render_template("vendor/vendor_home.html")

# ======================
# REGISTER
# ======================
@vendor_bp.route("/vendor/register", methods=["GET"])
def vendor_register_page():
    return render_template("vendor/vendor_register.html")
@vendor_bp.route("/vendor/register", methods=["POST"])
def vendor_register():
    try:
        data = request.get_json()

        print("TYPE:", type(data))
        print("DATA:", data)

        if not isinstance(data, dict):
            return jsonify({
                "success": False,
                "message": "Invalid JSON"
            }), 400

        required_fields = ["fullname", "email", "password"]

        for f in required_fields:
            if not data.get(f):
                return jsonify({
                    "success": False,
                    "message": f"Thiếu trường: {f}"
                }), 400

        # CALL SERVICE
        result = register_vendor(data)

        print(type(result))
        print(result)
        # 🔥 FIX QUAN TRỌNG NHẤT
        if not isinstance(result, dict):
            return jsonify({
                "success": False,
                "message": "Service trả về sai định dạng"
            }), 500

        if not result.get("success"):
            return jsonify({
                "success": False,
                "message": result.get("message")
            }), 400

        return jsonify({
            "success": True,
            "message": result.get("message")
        }), 201

    except Exception as e:
        print("REGISTER ERROR:", str(e))
        print(traceback.format_exc())

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500
# ======================
# LOGIN PAGE (tạm)
# ======================
@vendor_bp.route("/vendor/signin", methods=["GET", "POST"])
def vendor_signin():

    if request.method == "GET":
        return render_template("vendor/vendor_signin.html")

    email = request.form.get("email")
    password = request.form.get("password")

    user = User.query.filter_by(email=email).first()

    if not user:
        return render_template(
            "vendor/vendor_signin.html",
            message="Email không tồn tại"
        )

    if not check_password_hash(user.password, password):
        return render_template(
            "vendor/vendor_signin.html",
            message="Sai mật khẩu"
        )

    if user.status == "pending":
        return render_template(
            "vendor/vendor_signin.html",
            message="Hồ sơ của bạn đang chờ Admin xét duyệt."
        )

    if user.status == "active":
                session["vendor_id"] = user.id
                session["vendor_name"] = user.fullname

                restaurant = Restaurant.query.filter_by(
                    owner_id=user.id
                ).first()

                if not restaurant:
                    return redirect("/vendor/restaurant/create")

                return redirect("/vendor/dashboard")
        


    return render_template(
        "vendor/vendor_signin.html",
        message="Tài khoản không hợp lệ"
    )


# =========================
# DASHBOARD VENDOR
# =========================
@vendor_bp.route("/vendor/dashboard")
def vendor_dashboard():

    if "vendor_id" not in session:
        return redirect("/vendor/signin")

    restaurant = Restaurant.query.filter_by(
        owner_id=session["vendor_id"]
    ).first()

    if not restaurant:
        return redirect("/vendor/restaurant/create")

    today = date.today()

    foods = Food.query.filter_by(
        restaurant_id=restaurant.id
    ).all()
    for food in foods:

        exist = FoodDaily.query.filter_by(
            food_id=food.id,
            inventory_date=today
        ).first()

        if not exist:

            daily = FoodDaily(
                food_id=food.id,
                inventory_date=today,
                quantity=food.stock,
                remaining=food.stock,
                is_available=True
            )

            db.session.add(daily)

    db.session.commit()

    # =====================
    # FOOD DAILY
    # =====================

    today_inventory = FoodDaily.query.join(Food).filter(
        Food.restaurant_id == restaurant.id,
        FoodDaily.inventory_date == today
    ).all()

    active_foods = sum(
        1 for item in today_inventory
        if item.is_available
    )

    inactive_foods = sum(
        1 for item in today_inventory
        if not item.is_available
    )

    total_remaining = sum(
        item.remaining
        for item in today_inventory
    )

    low_stock_foods = [
        item
        for item in today_inventory
        if item.remaining <= 5
    ]

    # =====================
    # ORDERS
    # =====================

    new_orders = Order.query.filter_by(
        restaurant_id=restaurant.id,
        status="Pending"
    ).count()

    processing_orders = Order.query.filter_by(
        restaurant_id=restaurant.id,
        status="Preparing"
    ).count()

    completed_orders = Order.query.filter_by(
        restaurant_id=restaurant.id,
        status="Completed"
    ).count()

    revenue = db.session.query(
        func.sum(Order.total_price)
    ).filter(
        Order.restaurant_id == restaurant.id,
        Order.status == "Completed"
    ).scalar() or 0

    recent_orders = Order.query.filter_by(
        restaurant_id=restaurant.id
    ).order_by(
        Order.created_at.desc()
    ).limit(5).all()
    top_foods = (
    db.session.query(
        Food.name,
        func.sum(OrderItem.quantity).label("sold")
    )
    .join(
        OrderItem,
        Food.id == OrderItem.food_id
    )
    .group_by(
        Food.id
    )
    .order_by(
        func.sum(OrderItem.quantity).desc()
    )
    .limit(5)
    .all()
)
    revenue_chart = [0, 0, 0, 0, 0, 0, 0]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               
    return render_template(
        "vendor/vendor_dashboard.html",

        restaurant=restaurant,
        top_foods=top_foods,
        foods=foods,

        active_foods=active_foods,

        inactive_foods=inactive_foods,

        total_remaining=total_remaining,

        low_stock_foods=low_stock_foods,

        new_orders=new_orders,

        processing_orders=processing_orders,

        completed_orders=completed_orders,

        revenue=revenue,
        revenue_chart=revenue_chart,
        recent_orders=recent_orders
    )





# =========================
# CREATE RESTAURANT (FIXED)
# =========================
@vendor_bp.route(
    "/vendor/restaurant/create",
    methods=["GET"]
)
def restaurant_create_page():

    if "vendor_id" not in session:
        return redirect("/vendor/signin")

    return render_template(
        "vendor/restaurant_create.html"
    )
@vendor_bp.route(
    "/vendor/restaurant/store",
    methods=["POST"]
)
def restaurant_store():

    if "vendor_id" not in session:
        return redirect("/vendor/signin")

    restaurant = Restaurant(
        owner_id=session["vendor_id"],
        name=request.form["name"],
        address=request.form["address"],
        phone=request.form["phone"]
    )

    db.session.add(restaurant)
    db.session.commit()

    return redirect("/vendor/dashboard")
# =========================
# CREATE FOOD (FIXED)
# =========================
# =========================
# FOOD CREATE PAGE
# =========================
@vendor_bp.route(
    "/vendor/food/create",
    methods=["GET"]
)
def food_create_page():

    if "vendor_id" not in session:
        return redirect("/vendor/signin")

    categories = Category.query.all()

    return render_template(
        "vendor/vendor_food.html",
        categories=categories
    )
@vendor_bp.route(
    "/vendor/food/store",
    methods=["POST"]
)
def store_food():

    if "vendor_id" not in session:
        return redirect("/vendor/signin")

    restaurant = Restaurant.query.filter_by(
        owner_id=session["vendor_id"]
    ).first()

    image = request.files["image"]

    folder_name = restaurant.name

    upload_folder = os.path.join(
        "static",
        "images",
        folder_name
    )

    os.makedirs(
        upload_folder,
        exist_ok=True
    )

    filename = secure_filename(
        image.filename
    )

    image_path = os.path.join(
        upload_folder,
        filename
    )

    image.save(image_path)

    db_path = (
        f"images/{folder_name}/{filename}"
    )

    food = Food(
        restaurant_id=restaurant.id,
        category_id=request.form["category_id"],
        name=request.form["name"],
        price=float(request.form["price"]),
        stock=int(request.form["stock"]),
        description=request.form["description"],
        image=db_path,
        status="active"
    )

    db.session.add(food)
    db.session.commit()
    

    daily = FoodDaily(
        food_id=food.id,
        inventory_date=date.today(),
        quantity=food.stock,
        remaining=food.stock,
        is_available=True
    )

    db.session.add(daily)
    db.session.commit()

    return redirect("/vendor/dashboard")


# =========================
# nút bật tắt dashboard
# =========================
@vendor_bp.route(
    "/vendor/food/toggle/<int:id>"
)
def toggle_food(id):

    today = date.today()

    daily = FoodDaily.query.filter_by(
        food_id=id,
        inventory_date=today
    ).first()

    if not daily:
        return "not found"

    daily.is_available = not daily.is_available

    db.session.commit()

    return "ok"


# =========================
# DELETE FOOD
# =========================
@vendor_bp.route(
    "/vendor/food/delete/<int:id>"
)
def delete_food(id):

    food = Food.query.get_or_404(id)

    db.session.delete(food)

    db.session.commit()

    return redirect("/vendor/dashboard")
# =========================
# EDIT FOOD
# =========================
@vendor_bp.route(
    "/vendor/food/edit/<int:id>",
    methods=["GET", "POST"]
)
def edit_food(id):

    food = Food.query.get_or_404(id)

    if request.method == "POST":

        food.name = request.form["name"]

        food.price = request.form["price"]

        food.stock = request.form["stock"]

        food.description = request.form["description"]

        db.session.commit()

        return redirect("/vendor/dashboard")

    return render_template(
        "vendor/food_edit.html",
        food=food
    )

@vendor_bp.route("/vendor/orders")
def vendor_orders():

    vendor_id = session["vendor_id"]

    restaurant = Restaurant.query.filter_by(
        owner_id=vendor_id
    ).first()

    orders = Order.query.filter_by(
        restaurant_id=restaurant.id
    ).order_by(
        Order.created_at.desc()
    ).all()

    return render_template(
        "vendor/vendor_orders.html",
        orders=orders
    )
@vendor_bp.route("/vendor/orders/<int:order_id>/confirm")
def confirm_order(order_id):

    order = Order.query.get_or_404(order_id)

    order.status = "Confirmed"

    db.session.commit()

    return redirect("/vendor/orders")

@vendor_bp.route("/vendor/orders/<int:order_id>")
def order_detail(order_id):

    order = Order.query.get_or_404(order_id)

    return render_template(
        "vendor/order_detail.html",
        order=order
    )

