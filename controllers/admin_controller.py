from flask import Blueprint, render_template, jsonify
from services.admin_service import (
    get_vendor_requests,
    get_shipper_requests,
    approve_request,
    reject_request
)

admin_bp = Blueprint("admin", __name__)
from flask import Blueprint, render_template, request, session, redirect
from models.user_model import User
from werkzeug.security import check_password_hash

admin_auth_bp = Blueprint("admin_auth", __name__)
@admin_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "GET":
        return render_template("admin/login.html")

    email = request.form.get("email")
    password = request.form.get("password")

    user = User.query.filter_by(email=email, role="admin").first()

    if not user:
        return render_template("admin/login.html", message="Sai email")

    if not check_password_hash(user.password, password):
        return render_template("admin/login.html", message="Sai mật khẩu")

    session["admin_id"] = user.id
    session["admin_name"] = user.fullname

    return redirect("/admin/dashboard")

@admin_auth_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "GET":
        return render_template("admin/login.html")

    email = request.form.get("email")
    password = request.form.get("password")

    user = User.query.filter_by(email=email, role="admin").first()

    if not user:
        return render_template("admin/login.html", message="Sai email")

    if not check_password_hash(user.password, password):
        return render_template("admin/login.html", message="Sai mật khẩu")

    if user.status != "active":
        return render_template("admin/login.html", message="Tài khoản chưa active")

    session["admin_id"] = user.id
    session["admin_name"] = user.fullname

    return redirect("/admin/dashboard")
# 📌 Load trang admin
from flask import session, redirect
@admin_bp.route("/admin/dashboard")
def dashboard():

    if "admin_id" not in session:
        return redirect("/admin/login")

    vendors = get_vendor_requests()
    shippers = get_shipper_requests()

    return render_template(
        "admin/admin.html",
        vendors=vendors,
        shippers=shippers
    )

@admin_bp.route("/admin/approve/<int:id>", methods=["POST"])
def approve(id):
    approve_request(id)
    return jsonify({"status": "success"})


@admin_bp.route("/admin/reject/<int:id>", methods=["POST"])
def reject(id):
    reject_request(id)
    return jsonify({"status": "success"})