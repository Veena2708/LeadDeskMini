# LeadDesk Mini

A lightweight CRM-style lead management web application for capturing, organizing, and tracking customer inquiries.

## Overview

LeadDesk Mini provides a public inquiry form and a protected dashboard for managing customer leads. It demonstrates end-to-end web development, authentication, form validation, persistence, and deployment.

## Features

- Responsive lead capture form with server-side validation
- Authenticated dashboard and session management
- Lead search, filtering, status updates and deletion
- Dashboard counts for new, contacted and converted leads
- SQLAlchemy ORM and SQLite-based local development
- Flask-WTF forms and CSRF protection

## Architecture

```mermaid
flowchart LR
  A[Public inquiry form] --> B[Flask routes and validation]
  C[Admin dashboard] --> D[Authentication and session checks]
  D --> B
  B --> E[SQLAlchemy ORM]
  E --> F[(SQLite database)]
```

## Technology

Python · Flask · SQLAlchemy · Flask-Login · Flask-WTF · HTML · CSS · JavaScript

## Local development

1. Create and activate a Python virtual environment.
2. Run `pip install -r requirements.txt`.
3. Create an admin account securely: `flask --app app set-admin-password`.
4. Run `flask --app app run`.
5. Open the local URL shown in the terminal.

The admin command prompts for a password without echoing it. There are no default login credentials.

## Deployment

Use Gunicorn with `gunicorn app:app`, set `APP_ENV=production` and configure a unique `SECRET_KEY` in your hosting provider's private environment settings. A persistent database is recommended for production use.

For a host without shell access, provision or rotate an administrator using the temporary bootstrap environment variables documented in `.env.example`. Remove these variables after verifying the new login. Keep real passwords and secrets out of Git, and never expose a database containing real customer information.

## Repository structure

| Path | Purpose |
| --- | --- |
| `app.py` | Flask application, routes and administrator provisioning |
| `config.py` | Environment-specific configuration |
| `models.py`, `extensions.py`, `forms.py` | Data models, database integration and validation |
| `templates/`, `static/` | User interface and assets |
| `requirements.txt`, `.env.example` | Dependencies and environment configuration |

## Verification

Python syntax and static checks passed in the review environment. Full Flask runtime integration, production login, and hosting verification remain pending. No production-readiness or performance metrics are claimed.

## Repository

https://github.com/Veena2708/LeadDeskMini

## Scope

This is an educational portfolio project, not a production-hardened CRM service.

## Author and AI assistance

Gummidelli Veena Sahithi — B.Tech CSE (Artificial Intelligence & Machine Learning).

AI tools assisted with UI brainstorming, debugging, CSS, documentation and this hardening proposal. The review branch contains proposed changes pending owner review and runtime validation.

## Future improvements

- Automated unit and integration tests
- Role-based access control and audit logging
- Managed PostgreSQL and analytics
- CSV export and email notifications

## Before deploying this revision

Set a unique production session key and rotate the original administrator password privately. Do not expose the demo until these steps are verified. Check that the database is backed up and contains no real customer data before using it for demonstrations. Generated database and Python cache files are still tracked in the original repository; review and remove them from public distribution where appropriate, and assess any previously committed data before releasing.
