# 🏋️ Fitness Booking API

A backend REST API built using **FastAPI** that allows users to sign up, log in, and book fitness slots with JWT authentication.

---

## 🚀 Features

- User Signup with password hashing
- User Login with JWT authentication
- Protected routes using token
- Book fitness slots
- View user bookings
- SQLite database integration

---

## 🛠️ Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- JWT (python-jose)
- Passlib (bcrypt)

---

## 📁 Project Structure

fitness_booking_api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── token.py
│   ├── security.py
│   ├── dependencies.py
│   └── routers/
│       └── user.py
│
├── fitness.db
├── requirements.txt
├── README.md

---

## ⚙️ How to Run This Project

### 1. Clone Repository
```bash
git clone https://github.com/your-username/fitness-booking-api.git
cd fitness-booking-api