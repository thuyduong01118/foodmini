print("NEW USER SERVICE LOADED")
from models.user_model import User
from extensions import db
from werkzeug.security import generate_password_hash
import unicodedata
import re
def generate_username(fullname):

    # bỏ dấu
    text = unicodedata.normalize(
        'NFD',
        fullname
    )

    text = text.encode(
        'ascii',
        'ignore'
    ).decode('utf-8')

    # lowercase
    text = text.lower()

    # tách tên
    parts = text.split()

    if len(parts) >= 2:

        username = parts[-2] + parts[-1]

    else:

        username = parts[0]

    # bỏ ký tự đặc biệt
    username = re.sub(
        r'[^a-z0-9]',
        '',
        username
    )

    return username
def register_user(fullname,
                  email,
                  phone,
                  address,
                  password):

    existing = User.query.filter_by(
        email=email
    ).first()

    if existing:
        return "EMAIL_EXISTS"

    hashed_password = generate_password_hash(password)
    username = generate_username(
        fullname
    )
    new_user = User(

        fullname=fullname,

        email=email,

        phone=phone,

        address=address,



        password=hashed_password
    )
    
    db.session.add(new_user)

    db.session.commit()

    return "SUCCESS"