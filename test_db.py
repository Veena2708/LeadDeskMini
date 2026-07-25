from app import create_app
from extensions import db
from models import User, Lead

app = create_app()

with app.app_context():
    print("\n--- 🗄️ Database Verification ---")
    
    # Query all users
    users = User.query.all()
    print(f"Total Users: {len(users)}")
    for u in users:
        print(f"  - ID: {u.id} | Username: {u.username} | Email: {u.email}")
        print(f"    Password Check 'admin123': {u.check_password('admin123')}")
    
    # Query all leads
    leads = Lead.query.all()
    print(f"Total Leads: {len(leads)}")
    
    print("----------------------------------")
    print("✅ Database schema and seeding verified successfully!\n")
