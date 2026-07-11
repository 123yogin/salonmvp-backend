# Salon MVP — Backend

Flask REST API for the salon management MVP: authentication and the services,
staff, and analytics endpoints consumed by the
[salonmvp](https://github.com/123yogin/salonmvp) frontend.

## Features

- **AWS Cognito authentication** (`utils_cognito.py`) with token verification
- REST endpoints for salon services, staff, and business data
- **Neon (serverless PostgreSQL)** as the primary database, with SQLite for local runs
- SQL schema (`salon_schema.sql`) and a Neon initialisation helper (`init_neon.py`)
- Server-side sessions (Flask-Session)

## Tech stack

- Python + Flask
- PostgreSQL (Neon) / SQLite
- AWS Cognito for auth

## Getting started

```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # DB connection (Neon) + Cognito config
python init_neon.py           # initialise the database schema (Neon)
python run.py                 # starts the API
```

## Project structure

```
app/
├─ __init__.py       app factory
├─ config.py         configuration
├─ extensions.py     Flask extensions (db, session)
├─ models.py         data models
├─ routes.py         API routes
├─ auth.py           auth endpoints
└─ utils_cognito.py  Cognito token verification
run.py               entry point
salon_schema.sql     database schema
```
