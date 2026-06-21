from extensions import db
from models.user_model import User

# Vendor pending
def get_vendor_requests():
    return User.query.filter_by(role="vendor", status="pending").all()

# Shipper pending
def get_shipper_requests():
    return User.query.filter_by(role="shipper", status="pending").all()


def approve_request(user_id):
    user = User.query.get(user_id)
    if user:
        user.status = "active"
        db.session.commit()


def reject_request(user_id):
    user = User.query.get(user_id)
    if user:
        user.status = "rejected"
        db.session.commit()