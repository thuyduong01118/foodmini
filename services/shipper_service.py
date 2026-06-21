from models.user_model import User
from extensions import db
from werkzeug.security import generate_password_hash

def register_shipper(data):

    email = data.get("email")

    exist = User.query.filter_by(email=email).first()
    if exist:
        return {
            "success": False,
            "message": "Email đã tồn tại"
        }

    new_user = User(
        fullname=data.get("fullname"),
        email=email,
        password=generate_password_hash(data.get("password")),
        phone=data.get("phone"),
        address=data.get("address"),
        role="shipper",
        status="pending"
    )

    db.session.add(new_user)
    db.session.commit()

    return {
        "success": True,
        "message": "Đăng ký shipper thành công - chờ admin duyệt"
    }