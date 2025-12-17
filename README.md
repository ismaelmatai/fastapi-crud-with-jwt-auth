# FastAPI User Management CRUD API with JWT Authentication

A complete user management system built with FastAPI, PostgreSQL, and JWT authentication.

## Features

- User registration and authentication
- JWT token-based authentication
- Full CRUD operations for users
- Password hashing with bcrypt
- PostgreSQL database integration
- RESTful API design

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the root directory with your database and JWT configuration:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=local
DB_USER=postgres
DB_PASSWORD=qurco

# JWT Configuration
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Important**: 
- Change the `SECRET_KEY` to a secure random string for production
- Update the database credentials to match your PostgreSQL setup
- The `.env` file is already in `.gitignore` and won't be committed to version control

### 3. Database Setup

Make sure PostgreSQL is running and create a database (the name should match `DB_NAME` in your `.env` file):

```sql
CREATE DATABASE local;
```

### 4. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:
- Interactive API docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

![API Documentation Screenshot](docs/docs.png)

## API Endpoints

### Authentication

#### Register a new user
```
POST /auth/register
Body:
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "securepassword",
  "full_name": "John Doe"
}
```

#### Login
```
POST /auth/login
Body (form-data):
  username: johndoe
  password: securepassword

Response:
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

### User Management (Requires Authentication)

#### Get current user
```
GET /users/me
Headers:
  Authorization: Bearer <token>
```

#### Get all users
```
GET /users/?skip=0&limit=100
Headers:
  Authorization: Bearer <token>
```

#### Get user by ID
```
GET /users/{user_id}
Headers:
  Authorization: Bearer <token>
```

#### Update user
```
PUT /users/{user_id}
Headers:
  Authorization: Bearer <token>
Body:
{
  "email": "newemail@example.com",
  "username": "newusername",
  "full_name": "New Name",
  "password": "newpassword",
  "is_active": true
}
```

#### Delete user
```
DELETE /users/{user_id}
Headers:
  Authorization: Bearer <token>
```

## Security Notes

⚠️ **Important**: 
- Change the `SECRET_KEY` in your `.env` file before deploying to production!
- Never commit your `.env` file to version control (it's already in `.gitignore`)
- Generate a secure random key for production use (you can use: `python -c "import secrets; print(secrets.token_urlsafe(32))"`)

## Project Structure

```
.
├── main.py              # FastAPI application entry point
├── config.py            # Application settings and environment variables
├── database.py          # Database configuration and session management
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic schemas for request/response validation
├── auth.py              # JWT authentication utilities
├── routers/
│   ├── auth.py          # Authentication endpoints (register, login)
│   └── users.py         # User CRUD endpoints
├── .env                 # Environment variables (create this file, not in git)
├── .gitignore           # Git ignore rules
└── requirements.txt     # Python dependencies
```

## Usage Example

1. **Register a new user:**
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "username": "testuser",
    "password": "testpass123",
    "full_name": "Test User"
  }'
```

2. **Login to get token:**
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass123"
```

3. **Access protected endpoint:**
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

