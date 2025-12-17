from fastapi import FastAPI
from database import engine, Base
from routers import auth, users

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Management API",
    description="A CRUD API for user management with JWT authentication",
    version="1.0.0",
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)


@app.get("/")
def read_root():
    return {
        "message": "Welcome to User Management API",
        "docs": "/docs",
        "endpoints": {
            "auth": {
                "register": "POST /auth/register",
                "login": "POST /auth/login",
            },
            "users": {
                "get_current_user": "GET /users/me",
                "get_all_users": "GET /users/",
                "get_user": "GET /users/{user_id}",
                "update_user": "PUT /users/{user_id}",
                "delete_user": "DELETE /users/{user_id}",
            },
        },
    }
