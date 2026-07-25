# 🚀 LeadDesk Mini

### A Modern Full-Stack SaaS Lead Management Platform

> **Digital Heroes Internship Assignment Project**
>
> LeadDesk Mini is a modern lead management application that enables businesses to capture, organize, search, and manage customer inquiries through a secure admin dashboard. Built using Flask, SQLAlchemy, Flask-Login, and deployed on Render.

---
## 🌐 Live Demo

https://leaddesk-mini-qeef.onrender.com

# 🌟 Project Overview

LeadDesk Mini simulates a lightweight CRM (Customer Relationship Management) system used by growing businesses to manage incoming sales inquiries.

Visitors can submit project requirements through a professional landing page, while authenticated administrators can securely manage those leads from a protected dashboard.

The application focuses on clean architecture, responsive design, authentication, database management, and production deployment.

---

# 💡 Why I Built This

This project was developed as part of the Digital Heroes Full Stack Development Internship assignment.

Instead of creating only a contact form, I wanted to build a complete lead management workflow that demonstrates both frontend and backend development skills.

The goal was to simulate a real-world SaaS application capable of securely collecting customer inquiries and managing them through an authenticated admin portal.

---

# ⭐ Features

## Public Website

- Modern SaaS Landing Page
- Responsive Design
- Hero Section
- Interactive Lead Capture Form
- Client-side Validation
- Server-side Validation
- Flash Success Messages

---

## Admin Dashboard

- Secure Login using Flask-Login
- Password Hashing using Werkzeug
- Protected Routes
- View All Leads
- Search Leads
- Filter Leads
- Update Lead Status
- Delete Leads
- Dashboard Statistics
- Session Management
- Logout

---

## Database

Each submitted lead stores:

- ID
- Name
- Email
- Budget
- Project Requirement
- Status
- Created Date & Time

---

# 🧠 Engineering Decisions

Some important design decisions made during development include:

- Flask was selected because it provides a lightweight and modular framework for rapid full-stack development.
- SQLAlchemy ORM was used instead of raw SQL to improve maintainability and reduce SQL injection risks.
- Flask-Login was implemented for secure session-based authentication.
- Passwords are securely hashed using Werkzeug instead of storing plain-text passwords.
- SQLite was chosen for development because it requires no additional configuration while remaining compatible with PostgreSQL through SQLAlchemy.
- Both client-side and server-side validation were implemented to improve user experience while maintaining security.

---

# 🛠 Tech Stack

| Layer | Technologies |
|-------|--------------|
| Backend | Python, Flask |
| Database | SQLite, SQLAlchemy |
| Authentication | Flask-Login |
| Forms | Flask-WTF |
| Security | Werkzeug Password Hashing, CSRF Protection |
| Frontend | HTML5, CSS3, JavaScript |
| Deployment | Render |
| WSGI Server | Gunicorn |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```text
LeadDeskMini/

├── app.py
├── config.py
├── extensions.py
├── models.py
├── forms.py
├── requirements.txt
├── README.md

├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── admin.html

├── static/
│   ├── css/
│   │      style.css
│   ├── js/
│   │      script.js
│   └── images/

└── instance/
```

---

# ⚡ Local Setup

## Clone Repository

```bash
git clone https://github.com/Veena2708/LeadDeskMini.git

cd LeadDeskMini
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

# 🔑 Default Admin Credentials

Username

```
admin
```

Password

```
admin123
```

---

# 🚀 Deployment

The project is deployed on **Render**.

Deployment includes:

- Gunicorn WSGI Server
- Flask Production Configuration
- Environment Variables
- SQLite Database
- GitHub Integration
- Automatic Redeployment

---

# ⭐ Project Highlights

✔ Responsive SaaS Landing Page

✔ Flask Full-Stack Architecture

✔ SQLite Database Integration

✔ SQLAlchemy ORM

✔ Secure Authentication

✔ Password Hashing

✔ Protected Admin Dashboard

✔ Search Functionality

✔ Status Management

✔ Lead Deletion

✔ Flash Messages

✔ Render Deployment

✔ Mobile Responsive Design

---

# ⚙ Challenges Faced

During development I encountered several real-world engineering challenges:

- Learning Flask application architecture.
- Configuring Flask-Login authentication.
- Designing database models using SQLAlchemy.
- Managing sessions and protected routes.
- Debugging routing and template errors.
- Deploying a Flask application successfully on Render.
- Ensuring compatibility between development and production environments.

Solving these problems significantly improved my understanding of backend web development.

---

# 🚀 Future Improvements

Planned enhancements include:

- Email notifications for new leads
- Admin role management
- Export leads to CSV and Excel
- Interactive analytics dashboard
- REST API for CRM integrations
- Google OAuth Login
- Docker support
- PostgreSQL production database
- Unit & Integration Testing
- Dark/Light Theme Toggle

---

# 🤖 AI Usage Disclosure

AI tools were used to assist with brainstorming UI ideas, debugging Flask errors, refining CSS styling, and improving documentation.

All application architecture decisions, feature implementation, testing, debugging, deployment, and final integration were completed and verified by me. Every AI-generated suggestion was reviewed, modified where necessary, and tested before being incorporated into the project.

---

# 👩‍💻 Developer Reflection

Developing LeadDesk Mini helped me move beyond writing individual Python programs and understand how complete web applications are designed.

Through this project, I learned:

- Flask application structure
- Database design using SQLAlchemy
- Authentication and session management
- Responsive frontend development
- Deployment using Render
- Debugging and iterative development

This project strengthened my confidence in building full-stack web applications and reinforced the importance of writing maintainable, secure, and user-friendly software.

---

# 🙋 About Me

**G Veena Sahithi**

B.Tech – Computer Science (Artificial Intelligence & Machine Learning)

Passionate about AI, Machine Learning, and Full-Stack Development.

GitHub:
https://github.com/Veena2708

---

# 📄 License

This project was developed for educational purposes as part of the Digital Heroes Internship Assignment.
