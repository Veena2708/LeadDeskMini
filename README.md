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
├── README.md           # Master Documentation & Video Script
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
git clone https://github.com/your-username/LeadDeskMini.git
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

1. **Push your code to a public/private GitHub repository:**
   ```bash
   git init
   git add .
   git commit -m "Deploy LeadDesk Mini to Render"
   git remote add origin https://github.com/YOUR_GITHUB_USERNAME/LeadDeskMini.git
   git push -u origin main
   ```

2. **Log into Render (`https://render.com`):**
   - Click **New +** ➡️ **Web Service**.
   - Connect your GitHub repository `LeadDeskMini`.

3. **Configure Service Settings:**
   - **Name**: `leaddesk-mini`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

4. **Environment Variables (Advanced):**
   - Key: `SECRET_KEY` | Value: `your-production-secret-key-2026`
   - Key: `FLASK_ENV` | Value: `production`

5. **Click Create Web Service!** Render will automatically build and deploy your app.

---

## 🎥 Loom Video Presentation Transcript

**Title**: *LeadDesk Mini - Technical Walkthrough for Digital Heroes Internship*  
**Duration**: *3-4 Minutes*

### 🎙️ Intro (0:00 - 0:30)
> *"Hi Digital Heroes team! My name is [Your Name], a 4th-year Computer Science AIML student. Today, I'm excited to present **LeadDesk Mini**, a high-converting, production-ready Lead Management SaaS web application built with Python Flask, SQLAlchemy, Flask-Login, and modern Glassmorphism UI."*

### 🚀 Public Landing Page & Client Validation (0:30 - 1:30)
> *"Here on the public landing page, visitors are greeted with a modern 2026 SaaS layout. Let's look at our dual-layer validation engine. If I attempt to submit an empty form, our client-side JavaScript immediately highlights errors in red without reloading the page. Once valid inputs are entered, Flask-WTF verifies CSRF tokens and server-side rules, saving the lead to SQLite and triggering a green toast alert."*

### 🔐 Protected Admin Dashboard & Authentication (1:30 - 2:45)
> *"Next, let's navigate to `/admin`. Because this is a protected route, Flask-Login intercepts unauthorized users and redirects us to the Admin Login page. Logging in with our encrypted admin credentials brings us to the Executive Dashboard. Here we see live statistics cards displaying Total Leads, New Inquiries, and Converted Deals."*

### 📊 Filtering, Status Updates & Deletion (2:45 - 3:30)
> *"In our lead table, admins can perform instant live keyword searches or status filtering. We can update lead status dynamically from 'New' to 'Contacted' or 'Converted', which immediately updates our status badges and metric counters. We can also securely delete lead records with a confirmation prompt."*

### 🏁 Outro (3:30 - 3:45)
> *"LeadDesk Mini is built following strict industry standards—including the Application Factory Pattern, decoupled extensions, and password hashing—making it fully deployable on Render with Gunicorn. Thank you for watching!"*
