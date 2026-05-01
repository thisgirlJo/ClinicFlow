# ClinicFlow API

## Problem

Managing clinic workflows — appointments, patient records, and doctor access — is often disorganized and inefficient.
Many small clinics struggle with:

- Double-booked appointments
- Poor record-keeping
- Lack of secure, role-based access to patient data

This leads to wasted time, errors, and a poor patient experience.

---

## Solution

**ClinicFlow API** is a backend system designed to streamline clinic operations by providing:

- Secure JWT-based authentication for patients and doctors
- Appointment scheduling with automatic conflict prevention (no double-booking)
- Role-based access control — patients and doctors see only what they're allowed to
- Structured medical record management linked to appointments

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | Django 4.2 |
| API | Django REST Framework 3.14 |
| Authentication | SimpleJWT (JWT Bearer tokens) |
| Database | PostgreSQL |
| API Docs | drf-yasg (Swagger / ReDoc) |
| Filtering | django-filter |
| CORS | django-cors-headers |

---

## Project Structure

```
ClinicFlow/
├── Project/
│   ├── manage.py
│   ├── .env                  # Environment variables (not committed)
│   ├── ClinicFlow/           # Project configuration (settings, urls)
│   ├── Users/                # Authentication, user roles
│   ├── appointments/         # Booking, scheduling, conflict prevention
│   └── records/              # Medical records
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/clinicflow.git
cd clinicflow
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file inside the `Project/` directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=clinicflow
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Create the PostgreSQL database

```bash
psql -U postgres -c "CREATE DATABASE clinicflow;"
```

### 6. Run migrations

```bash
cd Project
python manage.py migrate
```

### 7. Create a superuser (admin access)

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

---

## API Documentation

Interactive docs are auto-generated and available once the server is running:

| UI | URL |
|---|---|
| Swagger | `http://127.0.0.1:8000/api/docs/` |
| ReDoc | `http://127.0.0.1:8000/api/redoc/` |
| Django Admin | `http://127.0.0.1:8000/admin/` |

---

## API Endpoints

### Authentication — `/api/auth/`

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | `/api/auth/register/` | Register a new user (patient or doctor) | Public |
| POST | `/api/auth/login/` | Obtain JWT access + refresh tokens | Public |
| POST | `/api/auth/token/refresh/` | Refresh an expired access token | Public |
| POST | `/api/auth/logout/` | Invalidate the refresh token | Authenticated |
| GET / PATCH | `/api/auth/profile/` | View or update own profile | Authenticated |
| PUT | `/api/auth/change-password/` | Change password | Authenticated |

### Appointments — `/api/appointments/`

| Method | Endpoint | Description | Access |
|---|---|---|---|
| GET | `/api/appointments/` | List own appointments | Authenticated |
| POST | `/api/appointments/` | Book a new appointment | Patients only |
| GET | `/api/appointments/<id>/` | View appointment details | Patient or Doctor involved |
| PATCH | `/api/appointments/<id>/` | Update appointment / add notes | Patient or Doctor involved |
| DELETE | `/api/appointments/<id>/` | Cancel an appointment (soft cancel) | Patient or Doctor involved |
| GET | `/api/appointments/doctors/` | List all available doctors | Authenticated |

### Medical Records — `/api/records/`

| Method | Endpoint | Description | Access |
|---|---|---|---|
| GET | `/api/records/` | List own medical records | Authenticated |
| POST | `/api/records/` | Create a new medical record | Doctors only |
| GET | `/api/records/<id>/` | View a medical record | Patient (read) or Doctor (read/write) |
| PATCH | `/api/records/<id>/` | Update a medical record | Doctor who created it |

---

## Roles & Permissions

| Action | Patient | Doctor |
|---|---|---|
| Register / Login | Yes | Yes |
| Book appointment | Yes | No |
| Cancel appointment | Yes | Yes |
| Confirm / complete appointment | No | Yes |
| Add doctor notes to appointment | No | Yes |
| Create medical record | No | Yes |
| View own medical records | Yes (read-only) | Yes (own records) |
| View list of doctors | Yes | Yes |

---

## Authentication

All protected endpoints require a Bearer token in the `Authorization` header:

```
Authorization: Bearer <access_token>
```

Obtain tokens via `POST /api/auth/login/` with `username` and `password`.

---

## Future Improvements

- Email / SMS appointment reminders
- Doctor availability scheduling (block-off times)
- Analytics dashboard
- Patient appointment history export
- Integration with external health record systems

---

## License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
