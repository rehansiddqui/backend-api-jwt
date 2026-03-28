# 🚀 Flask JWT Notes API (Full Stack)

## 📌 Overview

This project is a full-stack Notes API built using Flask (backend) and vanilla JavaScript (frontend).
It demonstrates secure authentication using JWT, role-based access control, structured logging, and full CRUD operations.

The system is designed with scalability and production-readiness in mind.

---

## ⚙️ Features

### 🔐 Authentication

- User Registration
- User Login with JWT token
- Password hashing using Werkzeug
- Secure token-based session handling

---

### 🛡️ Authorization (Role-Based Access)

- Role stored inside JWT (user/admin)
- Admin can access all notes
- Users can only access their own notes
- Ownership validation on update/delete

---

### 📝 Notes CRUD

- Create note
- View notes
- Update note
- Delete note

---

### 📊 Logging System (NEW)

- Implemented structured logging using Python logging module
- Logs stored in `logs/app.log`
- Tracks:
  - Login attempts
  - Errors (invalid credentials, unauthorized access)
  - Note operations (create/update/delete)
- Rotating log files to prevent overflow

---

### 🌐 Frontend

- Built using HTML + JavaScript
- Supports:
  - User registration & login
  - JWT token storage
  - CRUD operations
- Dynamically updates UI based on API responses

---

### 📦 API Testing (Postman)

- Postman collection included
- Environment variables used for token automation
- JWT token automatically stored after login
- Token auto-injected in Authorization headers

---

## 🛠️ Tech Stack

- Python (Flask)
- Flask-JWT-Extended
- Flask-SQLAlchemy
- SQLite (default database)
- HTML + JavaScript (Frontend)
- Postman (API testing)

---

## 📡 API Endpoints

### 🔐 Authentication

#### Register

POST /api/register

```json
{
  "name": "Rehan",
  "email": "rehan@test.com",
  "password": "abc123$%"
}