# Pulse Fitness

A small class-booking demo with a Django JSON API and a React + Vite frontend. The backend uses Django sessions for login and SQLite for local development.

## Requirements

- Python 3.9 or newer
- Node.js and npm

## Run locally

Open two terminals from the repository root.

### 1. Start Django

```bash
cd backend
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
python -m pip install "Django==4.2.30" django-cors-headers
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Django listens at `http://localhost:8000`. Add classes and members through the admin at `http://localhost:8000/admin/`. To book a class, the logged-in Django user's email must match a `Member` email.

### 2. Start the frontend

```bash
cd frontend
npm ci
npm run dev
```

Open the local URL printed by Vite (usually `http://localhost:5173`). The frontend is configured to call the Django server at `http://localhost:8000`.

## API routes

All API responses use JSON.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/classes/` | List classes and their available spots. |
| GET | `/api/classes/open/` | List classes with spots remaining. |
| GET | `/api/members/` | List members. |
| GET | `/api/bookings/` | List bookings; staff users only. |
| POST | `/api/login/` | Log in with `{"username":"...","password":"..."}` and create a session. |
| POST | `/api/book/` | Book a class with `{"class_id": 1}`. Requires a logged-in user whose email matches a member. |

The frontend sends session cookies with its requests. When calling the API from a browser, use credentials so the Django session cookie is included.

## Tests

From `backend/`, run:

```bash
python manage.py test
```

## Learning project notes

The current settings and booking/login views are for local learning. The booking and login views are CSRF-exempt, malformed JSON is not yet handled consistently, and duplicate bookings are not prevented. The member list currently includes email addresses. Before deploying, enable CSRF protection, validate request data, prevent duplicate bookings, restrict member data, and load `SECRET_KEY`, `DEBUG`, and `ALLOWED_HOSTS` from deployment configuration.
