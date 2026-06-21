from flask import Blueprint, render_template, request, jsonify, session, redirect
from extensions import db
from models.user_model import User
from werkzeug.security import check_password_hash
import traceback
from services.shipper_service import register_shipper

shipper_bp = Blueprint("shipper", __name__)

@shipper_bp.route("/shipper")
def shipper_home():
    return render_template("shipper/shipper_home.html")


# =====================
# REGISTER PAGE
# =====================
@shipper_bp.route("/shipper/register", methods=["GET"])
def shipper_register_page():
    return render_template("shipper/shipper_register.html")


# =====================
# REGISTER POST
# =====================
@shipper_bp.route("/shipper/register", methods=["POST"])
def shipper_register():
    try:
        data = request.form

        print("DATA RECEIVED:", data)

        if not data:
            return jsonify({"success": False, "message": "No JSON"}), 400

        result = register_shipper(data)

        return jsonify(result), 201

    except Exception as e:
        import traceback
        print("SHIPPER ERROR:", str(e))
        print(traceback.format_exc())   # 👈 CỰC QUAN TRỌNG

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

# =====================
# LOGIN
# =====================
@shipper_bp.route("/shipper/signin", methods=["GET", "POST"])
def shipper_signin():

    if request.method == "GET":
        return render_template("shipper/shipper_signin.html")

    email = request.form.get("email")
    password = request.form.get("password")

    user = User.query.filter_by(email=email, role="shipper").first()

    if not user:
        return render_template("shipper/shipper_signin.html",
                               message="Email không tồn tại")

    if not check_password_hash(user.password, password):
        return render_template("shipper/shipper_signin.html",
                               message="Sai mật khẩu")

    if user.status == "pending":
        return render_template("shipper/shipper_signin.html",
                               message="Chờ admin duyệt")

    if user.status == "active":
        session["shipper_id"] = user.id
        session["shipper_name"] = user.fullname
        return redirect("/shipper/dashboard")

    return render_template("shipper/shipper_signin.html",
                           message="Tài khoản không hợp lệ")


# =====================
# DASHBOARD
# =====================
from models.order_model import Order


@shipper_bp.route("/shipper/order/accept/<int:order_id>")
def accept_order(order_id):

    if "shipper_id" not in session:
        return redirect("/shipper/signin")

    order = Order.query.get_or_404(order_id)

    # chỉ nhận đơn confirmed
    if order.status != "Confirmed":
        return "invalid status"

    order.status = "Shipping"
    order.shipper_id = session["shipper_id"]

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Đã nhận đơn"
    })
@shipper_bp.route("/shipper/order/done/<int:order_id>")
def complete_order(order_id):

    if "shipper_id" not in session:
        return redirect("/shipper/signin")

    order = Order.query.get_or_404(order_id)

    # chỉ shipper của đơn mới được hoàn thành
    if order.shipper_id != session["shipper_id"]:
        return "không hợp lệ"

    order.status = "Delivered"

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Đơn đã hoàn thành"
    })
@shipper_bp.route("/shipper/dashboard")
def shipper_dashboard():

    if "shipper_id" not in session:
        return redirect("/shipper/signin")

    # đơn chờ nhận
    pending_orders = Order.query.filter_by(
        status="Confirmed"
    ).order_by(Order.created_at.desc()).all()

    # đơn đang giao của shipper này
    shipping_orders = Order.query.filter_by(
        status="Shipping",
        shipper_id=session["shipper_id"]
    ).order_by(Order.created_at.desc()).all()

    return render_template(
        "shipper/shipper_dashboard.html",
        pending_orders=pending_orders,
        shipping_orders=shipping_orders
    )

@shipper_bp.route("/order/done/<int:order_id>")
def done(order_id):
    order = Order.query.get(order_id)
    order.status = "completed"
    db.session.commit()

    return redirect(url_for("user.order_success", order_id=order_id))
