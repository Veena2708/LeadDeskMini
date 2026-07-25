from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db, login_manager

class User(db.Model, UserMixin):
    """
    User model for Admin authentication.
    Inherits from UserMixin to provide default Flask-Login implementations:
    is_authenticated, is_active, is_anonymous, and get_id().
    """
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        """Hashes raw password and stores hash string."""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verifies candidate password against stored hash."""
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Lead(db.Model):
    """
    Lead model representing customer inquiries captured from the landing page.
    """
    __tablename__ = 'leads'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False, index=True)
    budget = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='New', nullable=False) # Options: 'New', 'Contacted', 'Converted', 'Closed'
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    def to_dict(self):
        """Serializes Lead record to dictionary for API/JSON export."""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'budget': self.budget,
            'message': self.message,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

    def __repr__(self):
        return f'<Lead {self.name} - {self.status}>'


@login_manager.user_loader
def load_user(user_id):
    """
    Flask-Login user loader callback.
    Given a user ID from session, loads and returns the corresponding User object.
    """
    return User.query.get(int(user_id))