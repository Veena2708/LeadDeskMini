import os

# Base Directory of the application
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    """Base Configuration Class containing common settings."""
    # Secret Key used for session signing and CSRF token protection
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'leaddesk-mini-super-secret-key-2026'
    
    # SQLite Database URI configuration
    # Stores the database file inside the 'instance' folder
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'leaddesk.db')
        
    # Disable SQLAlchemy event system modification tracking to save resources
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(Config):
    """Development Configuration with Debug Mode enabled."""
    DEBUG = True


class ProductionConfig(Config):
    """Production Configuration for Render deployment."""
    DEBUG = False
    # Render provides DATABASE_URL starting with postgres://, SQLAlchemy requires postgresql://
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', '').replace('postgres://', 'postgresql://') or Config.SQLALCHEMY_DATABASE_URI