# HRMS Lite – Backend

## 📌 Project Overview

This is the **backend service** for **HRMS Lite**, a lightweight Human Resource Management System.
It provides RESTful APIs to manage employees and track daily attendance.

The backend is built using **Django** and **Django REST Framework**, designed to be simple, stable, and production-ready.

---

## 🚀 Features

### Employee Management

* Add new employees
* View all employees
* Delete an employee
* Prevent duplicate Employee IDs
* Validate email format

### Attendance Management

* Mark daily attendance (Present / Absent)
* Update attendance if already marked for the same date
* View attendance records per employee

### General

* RESTful API design
* Proper HTTP status codes
* Meaningful error messages
* CORS enabled for frontend integration
* Production-ready configuration

---

## 🛠 Tech Stack

* **Backend Framework**: Django 5.x
* **API Framework**: Django REST Framework
* **Database**:

  * SQLite (local development)
  * PostgreSQL (production – Render)
* **Deployment**: Render
* **WSGI Server**: Gunicorn

---

## 📂 Project Structure

```
backend/
├── backend/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── employees/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── attendance/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔗 API Endpoints

### Employee APIs

| Method | Endpoint               | Description        |
| ------ | ---------------------- | ------------------ |
| GET    | `/api/employees/`      | List all employees |
| POST   | `/api/employees/`      | Add new employee   |
| DELETE | `/api/employees/{id}/` | Delete employee    |

### Attendance APIs

| Method | Endpoint                        | Description                |
| ------ | ------------------------------- | -------------------------- |
| POST   | `/api/attendance/`              | Mark or update attendance  |
| GET    | `/api/attendance/{employeeId}/` | Get attendance by employee |

---

## ⚙️ Environment Variables (Production)

Set the following variables in **Render**:

```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=your-postgres-db-url
```

---

## ▶️ Run Backend Locally

### 1️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run migrations

```bash
python manage.py migrate
```

### 4️⃣ Start server

```bash
python manage.py runserver
```

Backend will run at:

```
http://127.0.0.1:8000/
```

---

## 🌐 Live Backend URL

```
https://hrbackend-35he.onrender.com/
```

Example:

```
https://hrbackend-35he.onrender.com/api/employees/
```

---

## ⚠️ Assumptions & Limitations

* Single admin user (no authentication required)
* Leave management and payroll are out of scope
* SQLite used for local development
* Basic validation implemented as per assignment scope

---

## ✅ Status

* Backend deployed successfully
* APIs tested and functional
* Connected with frontend application


