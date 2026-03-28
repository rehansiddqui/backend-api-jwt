# 🚀 Flask JWT Notes API (Full Stack)

## 📌 Overview

This project is a complete full-stack application built using Flask (backend) and vanilla JavaScript (frontend).
It demonstrates secure user authentication using JWT, role-based access control, and full CRUD operations on notes.

---

## ⚙️ Features

### 🔐 Authentication

* User Registration
* User Login with JWT token
* Password hashing using Werkzeug

---

### 🛡️ Authorization (Role-Based Access)

* Role stored inside JWT (user/admin)
* Admin can access all notes
* Users can only access their own notes
* Secure ownership validation on update/delete

---

### 📝 Notes CRUD

* Create note
* View notes
* Update note
* Delete note

---

### 🌐 Frontend

* Built using HTML + JavaScript
* Allows:

  * Register users
  * Login users
  * Store JWT token
  * Perform CRUD operations
* Displays API responses and updates UI dynamically

---

### 📦 API Documentation

* Postman collection included
* Postman environment variables are used to automatically manage JWT tokens across requests.
* All endpoints tested and verified
*Added proper loging system for errors ,crud and register or loging
---

## 🛠️ Tech Stack

* Python (Flask)
* Flask-JWT-Extended
* Flask-SQLAlchemy
* SQLite (for simplicity)
* HTML + JavaScript (Frontend)

---

## 📡 API Endpoints

### 🔐 Authentication

#### Register

POST /api/register

Request:
{
"name": "Rehan",
"email": "[rehan@test.com](mailto:rehan@test.com)",
"password": "abc123$%"
}

Response:
{
"message": "User registered"
}

---

#### Login

POST /api/login

Request:
{
"email": "[rehan@test.com](mailto:rehan@test.com)",
"password": "abc123$%"
}

Response:
{
"message": "Login successful",
"token": "your_jwt_token"
}

---

### 📝 Notes

#### Get Notes

GET /api/notes

Headers:
Authorization: Bearer <token>

Response:
{
"notes": [
{
"id": 1,
"content": "My first note"
}
]
}

---

#### Create Note

POST /api/notes

Request:
{
"content": "New note"
}

Response:
{
"message": "Note created"
}

---

#### Update Note

PUT /api/notes/<id>

Request:
{
"content": "Updated note"
}

Response:
{
"message": "Updated"
}

---

#### Delete Note

DELETE /api/notes/<id>

Response:
{
"message": "Deleted"
}

---

### ❌ Error Example

{
"error": "Unauthorized"
}

---

## 🔑 Authentication Flow

1. User logs in → receives JWT token
2. Token is stored in frontend
3. Token is sent in headers:
   Authorization: Bearer <token>
4. Backend validates token and extracts user + role

---

## 🧠 Role-Based Access Logic

* Role is embedded in JWT using additional claims
* Backend checks role before allowing access

Example:

* Admin → access all notes
* User → access only own notes

---

## ⚡ Setup Instructions

### 1. Clone Repository

git clone <your_repo_link>
cd project

---

### 2. Install Dependencies

pip install -r requirements.txt

---

### 3. Run Server

python app.py

Server runs on:
http://127.0.0.1:5000

---

### 4. Run Frontend

Open:
frontend/index.html
in your browser

---

## 📁 Project Structure

project/
├── app.py
├── README.md
├── Backend API - Final.postman_collection.json
├── logs/- app.log
└── frontend/- index.html
---

## 🧠 Scalability Notes

This project is designed to scale with:

* PostgreSQL / MySQL instead of SQLite
* Microservices architecture
* Redis caching
* Load balancing
* Docker deployment

---

## 👨‍💻 Author

Rehan Siddiqui
