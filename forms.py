from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class LeadForm(FlaskForm):
    """
    Public Lead Capture Form definition with server-side validation rules.
    CSRF Protection is automatically enabled by Flask-WTF.
    """
    name = StringField(
        'Full Name',
        validators=[
            DataRequired(message="Name is required."),
            Length(min=2, max=100, message="Name must be between 2 and 100 characters.")
        ]
    )

    email = StringField(
        'Work Email',
        validators=[
            DataRequired(message="Email address is required."),
            Email(message="Please provide a valid email address.")
        ]
    )

    budget = SelectField(
        'Estimated Budget',
        choices=[
            ('', 'Select budget range...'),
            ('$1,000 - $5,000', '$1,000 - $5,000'),
            ('$5,000 - $15,000', '$5,000 - $15,000'),
            ('$15,000 - $50,000', '$15,000 - $50,000'),
            ('$50,000+', '$50,000+')
        ],
        validators=[
            DataRequired(message="Please select a budget range.")
        ]
    )

    message = TextAreaField(
        'Project Requirements',
        validators=[
            DataRequired(message="Project message is required."),
            Length(min=10, max=1000, message="Message must be at least 10 characters long.")
        ]
    )

    submit = SubmitField('Submit Request')


class LoginForm(FlaskForm):
    """
    Admin Login Form with CSRF Protection.
    """
    username = StringField(
        'Username',
        validators=[DataRequired(message="Username is required.")]
    )

    password = PasswordField(
        'Password',
        validators=[DataRequired(message="Password is required.")]
    )

    submit = SubmitField('Sign In to Dashboard')