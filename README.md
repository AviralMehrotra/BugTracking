# Bug & Feature Tracker Backend 🐛✨

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1+-092e20.svg)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.15+-ff1709.svg)](https://www.django-rest-framework.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A robust, scalable backend for tracking bugs and features, built with **Django** and **Django REST Framework**. This project provides a structured way to manage software lifecycle tasks with role-based access control (RBAC) and automated status history tracking.

---

## 🚀 Key Features

- **Custom User Roles**: Multi-tenant style architecture with `Reporter`, `Developer`, and `Manager` roles.
- **Ticket Management**: Full CRUD for Bug/Feature tickets with priority and status levels.
- **Automated Logging**: `TicketStatusHistory` automatically records every status change, including the changer and timestamp.
- **Secure Authentication**: Built-in JWT (JSON Web Token) authentication using `djangorestframework-simplejwt`.
- **Role-Based Access Control (RBAC)**: Fine-grained permissions ensuring users only see and edit what they are authorized to.
- **Clean API Design**: Adheres to RESTful principles with structured response formats.

---

## 🛠️ Tech Stack

- **Framework**: Django
- **API**: Django REST Framework (DRF)
- **Auth**: SimpleJWT (JWT)
- **Database**: SQLite (default, easily portable to PostgreSQL)
- **Language**: Python

---

## 🏗️ Project Structure

```text
BugTracking/
├── bugtracker/           # Main project configuration
│   ├── settings.py       # App settings & JWT config
│   └── urls.py           # Root URL routing
├── tracker/              # Core application logic
│   ├── models.py         # Custom User, Ticket, and History models
│   ├── views.py          # Viewsets and Business Logic
│   ├── serializers.py    # Data transformation
│   └── permissions.py    # Custom RBAC logic
├── requirements.txt      # Project dependencies
└── manage.py             # Django entry point
```

---

## 🔐 Roles & Permissions

| Role          | Permissions                                                                        |
| :------------ | :--------------------------------------------------------------------------------- |
| **Reporter**  | Can create tickets; can only view/track tickets they created.                      |
| **Developer** | Can view all tickets; can update status and assignment.                            |
| **Manager**   | Full administrative access; same as Developer but with higher oversight potential. |

---

## 📡 API Documentation

### Authentication

- `POST /api/token/` - Obtain Access & Refresh tokens.
- `POST /api/token/refresh/` - Refresh expired access tokens.

### Tickets

- `GET /api/tickets/` - List tickets (Filtered by user role).
- `POST /api/tickets/` - Create a new ticket.
- `GET /api/tickets/{id}/` - Retrieve specific ticket details.
- `PUT/PATCH /api/tickets/{id}/` - Update ticket details (Status/Assignment).
- `DELETE /api/tickets/{id}/` - Remove a ticket.

---

## ⚙️ Setup & Installation

Follow these steps to get the project running locally:

### 1. Clone the Repository

```bash
git clone https://github.com/aviralmehrotra/BugTracking.git
cd BugTracking
```

### 2. Set up Virtual Environment

```bash
python -m venv venv
# On Windows
source venv/Scripts/activate
# On Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

### 6. Start Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/`.

---

## 📝 Future Scope

- **Email Notifications**: Alert developers when a ticket is assigned.
- **Frontend Dashboard**: A React/Next.js dashboard for visual tracking.
- **CSV Export**: Allow managers to export bug reports.
- **Dockerization**: Containerize the app for easier deployment.

---

## 👤 Author

**Aviral Mehrotra**

- GitHub: [@aviralmehrotra](https://github.com/aviralmehrotra)
- LinkedIn: [@aviralmehrotra9](https://www.linkedin.com/in/aviralmehrotra9/)

---

_Developed with ❤️ as a portfolio project._
