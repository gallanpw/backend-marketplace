# Backend Marketplace

Project Backend Marketplace Online on Cooperatives and Micro, Small and Medium Enterprises (MSMEs) Service of Sidoarjo Regency

## Tech Stack
- **Framework:** Flask 3.1.2
- **Database:** MySQL dengan PyMySQL
- **Password Hashing:** bcrypt
- **UUID:** uuid6

## Setup Database

### Query untuk membuat tabel users:
```sql
CREATE TABLE users (
    id VARCHAR(36) PRIMARY KEY COMMENT 'UUID v4',
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE COMMENT 'Flag untuk soft delete',
    deleted_at TIMESTAMP NULL DEFAULT NULL COMMENT 'Waktu soft delete',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_is_active (is_active),
    INDEX idx_deleted_at (deleted_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

## Installation

1. Clone repository
2. Setup virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # atau
   venv\Scripts\activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Buat file `.env`:
   ```
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_password
   DB_NAME=marketplace_db
   DB_PORT=3306
   FLASK_ENV=development
   ```

5. Jalankan aplikasi:
   ```bash
   python run.py
   ```

## API Endpoints - User CRUD

### 1. Register User
- **Endpoint:** `POST /api/users/register`
- **Body:**
  ```json
  {
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
  }
  ```
- **Success Response (201):**
  ```json
  {
    "message": "User registered successfully",
    "data": {
      "id": "uuid-here",
      "name": "John Doe",
      "email":  "john@example.com"
    }
  }
  ```

### 2. Get User Detail
- **Endpoint:** `GET /api/users/{user_id}`
- **Success Response (200):**
  ```json
  {
    "message": "User found",
    "data": {
      "id":  "uuid-here",
      "name": "John Doe",
      "email": "john@example.com",
      "is_active": true,
      "created_at": "2026-01-04 10:30:00",
      "updated_at": "2026-01-04 10:30:00"
    }
  }
  ```

### 3. Edit User
- **Endpoint:** `PUT/PATCH /api/users/{user_id}`
- **Body (salah satu atau semua):**
  ```json
  {
    "name":  "Jane Doe",
    "email":  "jane@example.com",
    "password": "newpassword123"
  }
  ```
- **Success Response (200):**
  ```json
  {
    "message": "User updated successfully",
    "data":  {
      "id": "uuid-here",
      "name":  "Jane Doe",
      "email": "jane@example.com",
      "is_active":  true,
      "created_at": "2026-01-04 10:30:00",
      "updated_at": "2026-01-04 10:35:00"
    }
  }
  ```

### 4.  Soft Delete User
- **Endpoint:** `DELETE /api/users/{user_id}`
- **Success Response (200):**
  ```json
  {
    "message": "User deleted successfully"
  }
  ```

## Progress Tracking

### ✅ Completed
- [x] Setup database MySQL dengan tabel users (UUID, soft delete)
- [x] Konfigurasi database connection dengan PyMySQL
- [x] Helper functions (UUID generation, password hashing)
- [x] CRUD User API: 
  - [x] Register User (POST /api/users/register)
  - [x] Get User Detail (GET /api/users/<uuid>)
  - [x] Edit User (PUT/PATCH /api/users/<uuid>)
  - [x] Soft Delete User (DELETE /api/users/<uuid>)

### 🔄 In Progress
- [ ] Unit Testing untuk CRUD User

### ⏳ Todo
- [ ] Authentication & JWT
- [ ] CRUD Product
- [ ] CRUD Order
- [ ] Review & Rating
- [ ] Payment Integration
- [ ] Email Notification
- [ ] Admin Dashboard API

## Testing dengan Postman

Semua endpoint sudah siap untuk ditest di Postman.  Import atau buat request sesuai dokumentasi API endpoints di atas.

---

**Last Updated:** 2026-01-04