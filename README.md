# LeadDesk Mini - Modern Lead Management System

> **Digital Heroes Internship Assignment Project**  
> A high-converting, production-ready SaaS application for capturing, organizing, and converting sales leads in real time.

---

## 🌟 Features Overview

- **Public High-Converting SaaS Landing Page**:
  - Hero section with gradient typography & floating status badges.
  - Features grid illustrating system architecture.
  - Interactive Lead Capture Form with client-side & server-side validation.

- **Dual-Layer Form Validation**:
  - **Client-side JS**: Instant inline validation & real-time regex checking.
  - **Server-side Flask-WTF**: Sanitization, type validation, and automatic CSRF attack protection.

- **Protected Admin Hub**:
  - Role-based session authentication with `Flask-Login` and `Werkzeug` PBKDF2 password hashing.
  - Metric summary cards (Total Leads, New Inquiries, Follow-ups, Converted Deals).

- **Lead Pipeline Management**:
  - Instant live search by lead name, email, or project requirement keywords.
  - Multi-status filtering (`New`, `Contacted`, `Converted`, `Closed`).
  - Dynamic status updating with color-coded badges.
  - Safe lead deletion with confirmation modal prompts.

---

## 🏗️ Architecture & Tech Stack

| Tier | Technologies Used |
|---|---|
| **Backend Framework** | Python 3.10+, Flask 3.0, Flask-SQLAlchemy, Flask-Login, Flask-WTF |
| **Database** | SQLite (Dev) / PostgreSQL compatible ORM via SQLAlchemy |
| **Security** | Werkzeug PBKDF2 Password Hashing, CSRF Protection, HTTP Session Cookies |
| **Frontend** | HTML5 (Semantic), CSS3 (Modern Glassmorphism Design System), Vanilla JS |
| **Typography & Icons**| Google Fonts (`Inter`, `Plus Jakarta Sans`), FontAwesome 6 CDN |
| **WSGI Server** | Gunicorn |
| **Deployment Platform** | Render |

---

## 📂 Project Directory Structure

```text
LeadDeskMini/
├── app.py              # Application Factory Pattern & Route Handlers
├── config.py           # Configuration classes (Dev & Prod)
├── extensions.py       # Decoupled Flask extensions (SQLAlchemy, LoginManager)
├── models.py           # Database Data Models (User, Lead) & user loader
├── forms.py            # Flask-WTF Form definitions (LeadForm, LoginForm)
├── test_db.py          # Verification & DB diagnostic script
├── requirements.txt    # Frozen dependencies for Gunicorn & Render deployment
├── README.md           # Master Documentation
├── templates/          # Jinja2 Dynamic HTML Templates
│   ├── base.html       # Master layout with navbar, alerts & footer
│   ├── index.html      # Landing Page & Lead Capture Form
│   ├── login.html      # Glassmorphism Admin Login Page
│   └── admin.html      # Protected Admin Dashboard & Data Table
└── static/             # Static Assets
    ├── css/
    │   └── style.css   # Modern SaaS CSS Design System
    └── js/
        └── script.js   # Client-side validation & notification engine
```

---

## ⚡ Quick Start & Local Setup

### 1. Clone Repository & Environment Setup
```bash
git clone https://github.com/Veena2708/LeadDeskMini.git
cd LeadDeskMini
```

### 2. Create Virtual Environment & Install Dependencies
```bash
python -m venv venv
# On Windows PowerShell:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Initialize & Verify Database
```bash
python test_db.py
```

### 4. Launch Application
```bash
python app.py
```
Open your browser at `http://127.0.0.1:5000/`.

---

## 🔑 Default Credentials

- **Admin Login Route**: `http://127.0.0.1:5000/login`
- **Username**: `admin`
- **Password**: `admin123`

---

## 🚀 Deployment Instructions for Render

1. **Push code to GitHub:**
   ```bash
   git add .
   git commit -m "Update LeadDesk Mini"
   git push -u origin main
   ```

2. **Log into Render (`https://render.com`):**
   - Click **New +** ➡️ **Web Service**.
   - Connect your GitHub repository `Veena2708/LeadDeskMini`.

3. **Configure Service Settings:**
   - **Name**: `leaddesk-mini`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

4. **Environment Variables (Optional):**
   - Key: `SECRET_KEY` | Value: `your-production-secret-key-2026`

5. **Click Create Web Service!** Render will automatically build and deploy your application.
