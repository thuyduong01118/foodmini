
from models.user_model import User
from extensions import db
from werkzeug.security import generate_password_hash
import traceback
def register_vendor(data):

    email = data.get("email")

    

    new_user = User(
        fullname=data.get("fullname"),
        email=email,
        password=generate_password_hash(data.get("password")),
        phone=data.get("phone"),
        address=data.get("address"),
        role="vendor",
        status="pending"
    )

    db.session.add(new_user)
    db.session.commit()
    print("ĐÃ TẠO VENDOR ID =", new_user.id)

    return {
        "success": True,
        "message": "Đăng ký thành công - chờ admin duyệt"
    }