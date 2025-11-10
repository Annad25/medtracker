# Weekly Medication Tracking API

A backend service built with **Django REST Framework** for tracking weekly medication injections and wellness logs.  
Implements authentication, validation, and analytics as part of a backend developer assessment.

---

## Overview

This project allows users to:
- Register and log in (JWT authentication)
- Record weekly medication doses (with validation: only one every 7 days)
- Log wellness symptoms with severity
- View reminders and analytics for adherence tracking
- Access all APIs securely via Swagger UI

---

## Features

 JWT-based authentication (register/login)  
 Weekly dose validation (only one every 7 days)  
 Wellness symptom logging  
 Analytics: total doses, adherence streak, missed weeks, avg severity  
 Reminder endpoint (next due date, on-track/overdue)  
 Swagger/OpenAPI documentation  
 Clean modular structure — `accounts` & `tracker` apps  
 ORM models, proper validation, permissions, and test coverage  

---

## Tech Stack

- **Framework:** Django 5.x
- **API:** Django REST Framework
- **Auth:** JWT (SimpleJWT)
- **Docs:** drf-spectacular (Swagger + Redoc)
- **Database:** SQLite (default)
- **Env Management:** django-environ

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/medtracker.git
cd medtracker
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Activate it:**

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Setup

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Update `.env` as needed:

```env
DJANGO_SECRET_KEY=replace-with-a-random-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=*
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
ACCESS_TOKEN_LIFETIME_MIN=60
REFRESH_TOKEN_LIFETIME_DAYS=7
```

### 5. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Run Server

```bash
python manage.py runserver
```

Access the project at **http://127.0.0.1:8000/api/docs/**

---

## Authentication Flow

### Register

**Endpoint:**
```
POST /api/auth/register/
```

**Request Body:**
```json
{
  "username": "anu123",
  "email": "anu@example.com",
  "password": "StrongPass123",
  "first_name": "Anushka",
  "last_name": "Debnath"
}
```

### Login

**Endpoint:**
```
POST /api/auth/login/
```

**Request Body:**
```json
{
  "username": "anu123",
  "password": "StrongPass123"
}
```

**Response:**
```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

**Using the Token:**

Use the access token in all future requests:
```
Authorization: Bearer <access_token>
```



---

## Documentation

- **Swagger UI:** http://127.0.0.1:8000/api/docs/
- **Redoc:** http://127.0.0.1:8000/api/redoc/

---


## Project Structure

```
medtracker/
├── accounts/           # User authentication app
├── tracker/            # Medication tracking app
├── medtracker/         # Main project settings
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```



