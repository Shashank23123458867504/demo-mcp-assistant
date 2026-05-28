# MCP Authentication Backend

A modular MCP-style AI backend built using FastAPI with JWT authentication, password hashing, protected routes, and SQLite integration.

## Features

* User Registration API
* User Login API
* JWT Authentication
* Protected Routes
* Password Hashing with bcrypt
* SQLite Database Integration
* Modular Backend Structure
* Authorization Header Validation
* FastAPI Swagger Documentation
* MCP-Oriented Backend Architecture

---

## Tech Stack

* Python
* FastAPI
* SQLite
* Passlib (bcrypt)
* python-jose (JWT)
* Uvicorn
* Pydantic

---

## Project Structure

```txt
mcp-proj/
│
├── auth/
│   ├── hashing.py
│   ├── jwt_handler.py
│   └── __init__.py
│
├── database/
│   ├── db.py
│   └── __init__.py
│
├── main.py
├── create_db.py
├── requirements.txt
├── .env
└── .gitignore
```

---

## Authentication Flow

```text
Register User
      ↓
Hash Password
      ↓
Store User in SQLite
      ↓
Login Verification
      ↓
Generate JWT Token
      ↓
Access Protected Routes
```

---

## API Endpoints

### Register User

```http
POST /register
```

Request Body:

```json
{
  "username": "Shashank",
  "password": "admin123"
}
```

---

### Login User

```http
POST /login
```

Response:

```json
{
  "access_token": "JWT_TOKEN",
  "token_type": "bearer"
}
```

---

### Protected Profile Route

```http
GET /profile
```

Authorization Header:

```text
Authorization: Bearer <JWT_TOKEN>
```

---

## Setup Instructions

### Clone Repository

```bash
git clone <repo-url>
cd mcp-proj
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Create Environment Variables

Create `.env` file:

```env
SECRET_KEY=your_secret_key
```

---

### Create Database

```bash
python create_db.py
```

---

### Run FastAPI Server

```bash
uvicorn main:app --reload
```

---

## Swagger API Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

## Current Progress

* JWT Authentication
* Protected Routes
* SQLite Integration
* MCP Backend Foundation
* Authorization Flow
* Authentication Testing using curl

---

## Planned Improvements

* Protected Chat Endpoint
* Conversation Memory
* Chat History API
* Vector Database Integration
* RAG Pipeline
* Streaming Responses
* Dockerization
* Logging & Monitoring
* Role-Based Access Control
* Semantic Search

---

## Learning Outcomes

This project helped in understanding:

* JWT Authentication Flow
* Password Hashing
* Authorization Headers
* FastAPI Dependency Injection
* Protected API Routes
* SQLite Database Operations
* Backend API Architecture
* MCP-Oriented AI Backend Design

---

## Author

Shashank S
