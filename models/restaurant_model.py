from extensions import db
from datetime import datetime

class Restaurant(db.Model):
    __tablename__ = 'restaurants'

    id = db.Column(db.Integer, primary_key=True)

    owner_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    name = db.Column(db.String(100), nullable=False)

    description = db.Column(db.Text)

    status = db.Column(db.String(20), default='open')

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Restaurant {self.name}>"