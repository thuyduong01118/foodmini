from flask import Blueprint, render_template, request, jsonify
from extensions import db

from models.food_model import Food
from models.category_model import Category
from models.order_model import Order
from models.order_item_model import OrderItem

from services.user_service import register_user  
from flask import session
from werkzeug.security import check_password_hash
from models.user_model import User
from models.restaurant_model import Restaurant
from datetime import datetime
from flask import Blueprint, render_template, request, session, redirect, url_for, flash
# =========================
# BLUEPRINT
# =========================
user_bp = Blueprint('user', __name__)

# =========================
# TRANG CHỦ (/)
# =========================
@user_bp.route("/")
def home():

    foods = db.session.query(
        Food,
        Restaurant
    ).join(
        Restaurant,
        Food.restaurant_id == Restaurant.id
    ).filter(
        Food.status == "active"
    ).limit(12).all()

    categories = Category.query.all()

    restaurants = Restaurant.query.limit(4).all()

    current_time = datetime.now().time()

    for restaurant in restaurants:

        if restaurant.open_time and restaurant.close_time:

            restaurant.is_open = (
                restaurant.open_time <= current_time <= restaurant.close_time
            )

        else:

            restaurant.is_open = False

    return render_template(
        "user/home.html",
        foods=foods,
        categories=categories,
        restaurants=restaurants
    )
# tìm kiems món ăn
@user_bp.route("/search")
def search_food():

    keyword = request.args.get("keyword", "")

    foods = db.session.query(
        Food,
        Restaurant
    ).join(
        Restaurant,
        Food.restaurant_id == Restaurant.id
    ).filter(
        Food.name.ilike(f"%{keyword}%")
    ).all()

    return render_template(
        "user/search_result.html",
        foods=foods,
        keyword=keyword
    )


# =========================
# DANH SÁCH MÓN ĂN (/foods)
# =========================
@user_bp.route("/foods")
def foods():
    foods = Food.query.all()

    return render_template(
        "user/foods.html",
        restaurants=restaurants,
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
# bỏ đồ vô giỏ
# =========================
@user_bp.route("/add-to-cart/<int:food_id>")
def add_to_cart(food_id):

    if not session.get("user_id"):
        return redirect(url_for("user.signin_page"))

    food = Food.query.get_or_404(food_id)

    cart = session.get("cart", {})

    # Nếu giỏ đã có món
    if cart:

        first_food_id = int(next(iter(cart)))

        first_food = Food.query.get(first_food_id)

        if first_food.restaurant_id != food.restaurant_id:

            flash(
                "Bạn chỉ có thể đặt món từ một quán trong cùng một đơn hàng!",
                "warning"
            )

            return redirect(url_for("user.home"))

    food_id = str(food_id)

    if food_id in cart:
        cart[food_id] += 1
    else:
        cart[food_id] = 1

    session["cart"] = cart

    flash("Đã thêm vào giỏ hàng", "success")

    return redirect(url_for("user.view_cart"))


@user_bp.route("/cart")
def view_cart():

    cart = session.get("cart", {})

    foods = []
    total = 0

    restaurant_ids = set()

    for food_id, quantity in cart.items():

        food = Food.query.get(int(food_id))

        if food:

            subtotal = food.price * quantity

            foods.append({
                "food": food,
                "quantity": quantity,
                "subtotal": subtotal
            })

            total += subtotal

            restaurant_ids.add(food.restaurant_id)

    shipping_fee = len(restaurant_ids) * 5000

    return render_template(
        "user/cart.html",
        foods=foods,
        total=total,
        shipping_fee=shipping_fee
    )

# =========================
# tăng số lượng món
# ========================
@user_bp.route("/cart/increase/<int:food_id>")
def increase_cart(food_id):

    cart = session.get("cart", {})

    food_id = str(food_id)

    if food_id in cart:
        cart[food_id] += 1

    session["cart"] = cart

    return redirect(url_for("user.view_cart"))

# =========================
# giảm số lượng món
# ========================
@user_bp.route("/cart/decrease/<int:food_id>")
def decrease_cart(food_id):

    cart = session.get("cart", {})

    food_id = str(food_id)

    if food_id in cart:

        cart[food_id] -= 1

        if cart[food_id] <= 0:
            del cart[food_id]

    session["cart"] = cart

    return redirect(url_for("user.view_cart"))


# =========================
# xóa món
# ========================
@user_bp.route("/cart/remove/<int:food_id>")
def remove_cart(food_id):

    cart = session.get("cart", {})

    food_id = str(food_id)

    if food_id in cart:
        del cart[food_id]

    session["cart"] = cart

    return redirect(url_for("user.view_cart"))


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

@user_bp.route("/admin")
def admin_dashboard():

    if session.get("role") != "admin":
        return "Không có quyền", 403

    return render_template("admin/dashboard.html")

# =========================
# thanh toán
# =========================
@user_bp.route("/checkout")
def checkout():

    if not session.get("user_id"):
        return redirect(url_for("user.signin_page"))

    cart = session.get("cart", {})

    if not cart:
        return redirect(url_for("user.view_cart"))

    total = 0

    for food_id, quantity in cart.items():

        food = Food.query.get(int(food_id))

        total += food.price * quantity

    # Lấy restaurant_id từ món đầu tiên trong giỏ
    first_food_id = list(cart.keys())[0]

    first_food = Food.query.get(int(first_food_id))

    restaurant_id = first_food.restaurant_id

    # Tạo đơn hàng
    order = Order(
        restaurant_id=restaurant_id,
        user_id=session["user_id"],
        total_price=total,
        delivery_address="KTX OU",
        payment_method="COD",
        status="Pending"
    )

    db.session.add(order)
    db.session.commit()

    # Tạo chi tiết đơn hàng
    for food_id, quantity in cart.items():

        food = Food.query.get(int(food_id))

        item = OrderItem(
            order_id=order.id,
            food_id=food.id,
            quantity=quantity,
            price=food.price
        )

        db.session.add(item)

        # Trừ tồn kho nếu có cột stock
        # food.stock -= quantity

    db.session.commit()

    # Xóa giỏ hàng
    session["cart"] = {}

    return redirect(
    url_for(
        "user.delivery_tracking",
        order_id=order.id
    )
)



#payment
@user_bp.route("/payment")
def payment_page():

    if not session.get("cart"):
        return redirect(url_for("user.view_cart"))

    return render_template("user/payment.html")

#xu ly thanh toan
@user_bp.route("/process-payment", methods=["POST"])
def process_payment():

    payment_method = request.form.get("payment_method")

    if payment_method == "BANKING":

        flash(
            "Hiện tại chức năng chuyển khoản chưa thể sử dụng.",
            "warning"
        )

        return redirect(url_for("user.payment_page"))

    return redirect(url_for("user.checkout"))

#tracking
@user_bp.route("/delivery/<int:order_id>")
def delivery_tracking(order_id):

    order = Order.query.get_or_404(order_id)

    return render_template(
        "user/delivery_tracking.html",
        order=order
    )

#thanh toán thành công


@user_bp.route("/order-success/<int:order_id>")
def order_success(order_id):
    order = Order.query.get_or_404(order_id)

    return render_template("user/order_sucess.html", order=order)
@user_bp.route("/delivery/<int:order_id>/json")
def delivery_json(order_id):

    order = Order.query.get_or_404(order_id)

    return jsonify({
        "status": order.status
    })

