# 🚀 Flask JWT Notes API

## 📌 Overview
This project is a secure REST API built using Flask. It implements JWT-based authentication and provides full CRUD functionality for managing user-specific notes.

---

## ⚙️ Features
- User Registration & Login
- JWT Authentication
- Protected Routes
- CRUD Operations (Create, Read, Update, Delete)
- User-specific data access (ownership enforced)
- Input validation & error handling

---

## 🛠️ Tech Stack
- Python
- Flask
- Flask-JWT-Extended
- Flask-SQLAlchemy
- SQLite

---

## 📦 Requirements
Only core dependencies are listed. Additional dependencies will be installed automatically.

---

## 📡 API Endpoints

### 🔐 Authentication
- `POST /api/register` → Register a new user  
- `POST /api/login` → Login & receive JWT token  

---

### 📝 Notes
- `GET /api/notes` → Get all user notes  
- `POST /api/notes` → Create a note  
- `PUT /api/notes/<id>` → Update a note  
- `DELETE /api/notes/<id>` → Delete a note  

---

### 👤 Account
- `DELETE /api/delete-account` → Delete user account  

---

## 🔑 Authentication Usage

All protected routes require a JWT token in headers:
