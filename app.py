import os
import click
from flask import Flask
from config import DevelopmentConfig, ProductionConfig
from extensions import db, login_manager
from flask_wtf.csrf import CSRFProtect, generate_csrf

def create_app(config_class=None):
    """
    Application Factory Pattern for LeadDesk Mini.
    Initializes Flask application, binds extensions, and prepares instance folder.
    """
    if config_class is None:
        production = os.getenv('APP_ENV', '').lower() == 'production' or os.getenv('RENDER', '').lower() == 'true'
        config_class = ProductionConfig if production else DevelopmentConfig
    app = Flask(__name__)
    app.config.from_object(config_class)
    if not app.config.get('SECRET_KEY'):
        raise RuntimeError('Set SECRET_KEY before starting the production application.')

    # Ensure the 'instance' folder exists for SQLite DB
    instance_path = os.path.join(app.root_path, 'instance')
    os.makedirs(instance_path, exist_ok=True)

    # Initialize extensions with app context
    db.init_app(app)
    login_manager.init_app(app)
    CSRFProtect(app)

    # Global Context Processor to make csrf_token available in templates
    @app.context_processor
    def inject_csrf_token():
        return dict(csrf_token=generate_csrf)

    # Import models within factory to register with SQLAlchemy
    import models

    # Create tables. Optional operator-managed bootstrap for hosts without shell access.
    with app.app_context():
        db.create_all()
        admin_password = os.getenv("ADMIN_BOOTSTRAP_PASSWORD")
        if admin_password:
            if len(admin_password) < 12:
                raise RuntimeError("ADMIN_BOOTSTRAP_PASSWORD must be at least 12 characters.")
            username = os.getenv("ADMIN_BOOTSTRAP_USERNAME", "").strip()
            email = os.getenv("ADMIN_BOOTSTRAP_EMAIL", "").strip()
            if not username or not email:
                raise RuntimeError("Set ADMIN_BOOTSTRAP_USERNAME and ADMIN_BOOTSTRAP_EMAIL.")
            user = models.User.query.filter_by(username=username).first()
            rotate = os.getenv("ADMIN_ROTATE_PASSWORD") == "1"
            if user is None:
                user = models.User(username=username, email=email)
                user.set_password(admin_password)
                db.session.add(user)
                db.session.commit()
            elif rotate and not user.check_password(admin_password):
                user.set_password(admin_password)
                db.session.commit()

    @app.cli.command("set-admin-password")
    @click.option("--username", prompt=True)
    @click.option("--email", prompt=True)
    @click.password_option()
    def set_admin_password(username, email, password):
        """Create an admin or rotate an existing account through the host CLI."""
        if len(password) < 12:
            raise click.ClickException("Use a password of at least 12 characters.")
        user = models.User.query.filter_by(username=username).first()
        if user is None:
            user = models.User(username=username, email=email)
            db.session.add(user)
        user.set_password(password)
        db.session.commit()
        click.echo("Admin password updated.")

    @app.route('/health')
    def health_check():
        """Basic health check endpoint to test setup."""
        return {'status': 'healthy', 'app': 'LeadDesk Mini', 'version': '1.0.0'}

    @app.route('/')
    def index():
        """Public SaaS Landing Page."""
        from flask import render_template
        from forms import LeadForm
        form = LeadForm()
        return render_template('index.html', form=form)

    @app.route('/submit-lead', methods=['POST'])
    def submit_lead():
        """
        Processes lead capture form submission.
        Validates data server-side, persists record to database, and triggers flash alert.
        """
        from flask import render_template, redirect, url_for, flash
        from forms import LeadForm
        from models import Lead

        form = LeadForm()
        if form.validate_on_submit():
            new_lead = Lead(
                name=form.name.data.strip(),
                email=form.email.data.strip().lower(),
                budget=form.budget.data,
                message=form.message.data.strip(),
                status='New'
            )
            try:
                db.session.add(new_lead)
                db.session.commit()
                flash("🚀 Thank you! Your request has been received. Our team will contact you shortly.", "success")
                return redirect(url_for('index'))
            except Exception as e:
                db.session.rollback()
                flash("An error occurred while processing your request. Please try again.", "danger")
                return redirect(url_for('index'))

        return render_template('index.html', form=form)

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """
        Handles Admin Login authentication.
        Validates credentials with password hashes and registers session with Flask-Login.
        """
        from flask import render_template, redirect, url_for, flash, request
        from flask_login import login_user, current_user
        from forms import LoginForm
        from models import User

        if current_user.is_authenticated:
            return redirect(url_for('admin'))

        form = LoginForm()
        if form.validate_on_submit():
            username = form.username.data.strip()
            password = form.password.data

            user = User.query.filter_by(username=username).first()

            if user and user.check_password(password):
                login_user(user)
                flash(f"Welcome back, {user.username}! Access granted.", "success")
                next_page = request.args.get('next')
                return redirect(next_page or url_for('admin'))
            else:
                flash("Invalid username or password. Please try again.", "danger")

        return render_template('login.html', form=form)

    @app.route('/admin')
    def admin():
        """
        Protected Admin Dashboard Handler.
        Requires authenticated session. Displays metrics and lead table.
        """
        from flask import render_template
        from flask_login import login_required
        from models import Lead

        # Require login
        from flask_login import current_user
        if not current_user.is_authenticated:
            from flask import redirect, url_for, flash
            flash("Please log in to access the LeadDesk Dashboard.", "warning")
            return redirect(url_for('login'))

        leads = Lead.query.order_by(Lead.created_at.desc()).all()

        # Compute Dashboard Metric Counters
        total_leads = len(leads)
        new_leads = sum(1 for lead in leads if lead.status == 'New')
        contacted_leads = sum(1 for lead in leads if lead.status == 'Contacted')
        converted_leads = sum(1 for lead in leads if lead.status == 'Converted')

        return render_template(
            'admin.html',
            leads=leads,
            total_leads=total_leads,
            new_leads=new_leads,
            contacted_leads=contacted_leads,
            converted_leads=converted_leads
        )

    @app.route('/update-lead-status/<int:lead_id>', methods=['POST'])
    def update_lead_status(lead_id):
        """Updates the pipeline status of a specific lead."""
        from flask import request, redirect, url_for, flash
        from flask_login import current_user
        from models import Lead

        if not current_user.is_authenticated:
            return redirect(url_for('login'))

        lead = Lead.query.get_or_404(lead_id)
        new_status = request.form.get('status')

        valid_statuses = ['New', 'Contacted', 'Converted', 'Closed']
        if new_status in valid_statuses:
            lead.status = new_status
            db.session.commit()
            flash(f"Status for lead '{lead.name}' updated to '{new_status}'.", "success")
        else:
            flash("Invalid status selected.", "danger")

        return redirect(url_for('admin'))

    @app.route('/delete-lead/<int:lead_id>', methods=['POST'])
    def delete_lead(lead_id):
        """Deletes a specific lead record from database."""
        from flask import redirect, url_for, flash
        from flask_login import current_user
        from models import Lead

        if not current_user.is_authenticated:
            return redirect(url_for('login'))

        lead = Lead.query.get_or_404(lead_id)
        lead_name = lead.name
        db.session.delete(lead)
        db.session.commit()

        flash(f"Lead record for '{lead_name}' has been deleted.", "success")
        return redirect(url_for('admin'))

    @app.route('/logout')
    def logout():
        """Logs out authenticated user and clears session."""
        from flask import redirect, url_for, flash
        from flask_login import logout_user
        logout_user()
        flash("You have been safely logged out.", "info")
        return redirect(url_for('login'))

    return app

# Instantiate app for direct execution
app = create_app()

if __name__ == '__main__':
    app.run(debug=app.config['DEBUG'], port=5000)