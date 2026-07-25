from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Instantiate SQLAlchemy ORM instance
db = SQLAlchemy()

# Instantiate Flask-Login Manager instance
login_manager = LoginManager()
# Set login view endpoint so unauthorized users are redirected to login page
login_manager.login_view = 'login'
login_manager.login_message_category = 'warning'
login_manager.login_message = 'Please log in to access the LeadDesk Dashboard.'