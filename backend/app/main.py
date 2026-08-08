
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from pathlib import Path
import json
import uuid
import bcrypt

# ============================================================
# Route Imports
# ============================================================

from app.api.routes.customer import router as customer_router
from app.api.routes.loan import router as loan_router
from app.api.routes.chat import router as chat_router

from app.core.security import create_access_token


# ============================================================
# FastAPI Application
# ============================================================

app = FastAPI(
    title="Bajaj Conversational AI",
    description="Conversational Loan & Mutual Fund Assistant",
    version="0.1.0",
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# Register API Routers
# ============================================================

app.include_router(customer_router)
app.include_router(loan_router)
app.include_router(chat_router)


# ============================================================
# User Storage
# ============================================================

USERS_FILE = Path("data/users.json")


def ensure_users_file():

    USERS_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if not USERS_FILE.exists():

        USERS_FILE.write_text(
            "[]",
            encoding="utf-8"
        )


def load_users():

    ensure_users_file()

    with open(
        USERS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_users(users):

    ensure_users_file()

    with open(
        USERS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            users,
            file,
            indent=4
        )


# ============================================================
# Request Models
# ============================================================

class RegisterRequest(BaseModel):

    name: str
    email: EmailStr
    password: str
    customer_id: str


class LoginRequest(BaseModel):

    email: EmailStr
    password: str


# ============================================================
# Health Check
# ============================================================

@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "service": "bajaj-conversational-ai",
        "version": "0.1.0",
        "storage": "local",
    }


# ============================================================
# Register
# ============================================================

@app.post("/auth/register")
async def register(request: RegisterRequest):

    users = load_users()

    email = request.email.lower()

    # --------------------------------------------------------
    # Check duplicate email
    # --------------------------------------------------------

    for user in users:

        if user["email"] == email:

            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

    # --------------------------------------------------------
    # Check duplicate customer ID
    # --------------------------------------------------------

    for user in users:

        if user.get("customer_id") == request.customer_id:

            raise HTTPException(
                status_code=400,
                detail="Customer already linked to another account"
            )

    # --------------------------------------------------------
    # Hash password
    # --------------------------------------------------------

    password_hash = bcrypt.hashpw(
        request.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    # --------------------------------------------------------
    # Create user
    # --------------------------------------------------------

    new_user = {
        "id": str(uuid.uuid4()),
        "name": request.name,
        "email": email,
        "password_hash": password_hash,
        "customer_id": request.customer_id
    }

    users.append(new_user)

    save_users(users)

    return {
        "message": "Registration successful",
        "user": {
            "id": new_user["id"],
            "name": new_user["name"],
            "email": new_user["email"],
            "customer_id": new_user["customer_id"]
        }
    }


# ============================================================
# Login
# ============================================================

@app.post("/auth/login")
async def login(request: LoginRequest):

    users = load_users()

    email = request.email.lower()

    # --------------------------------------------------------
    # Find user
    # --------------------------------------------------------

    user = next(
        (
            user
            for user in users
            if user["email"] == email
        ),
        None
    )

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # --------------------------------------------------------
    # Verify password
    # --------------------------------------------------------

    password_valid = bcrypt.checkpw(
        request.password.encode("utf-8"),
        user["password_hash"].encode("utf-8")
    )

    if not password_valid:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # --------------------------------------------------------
    # Make sure customer is linked
    # --------------------------------------------------------

    customer_id = user.get("customer_id")

    if not customer_id:

        raise HTTPException(
            status_code=400,
            detail="User is not linked to a customer profile"
        )

    # --------------------------------------------------------
    # Create JWT
    # --------------------------------------------------------

    access_token = create_access_token(
        user_id=user["id"],
        customer_id=customer_id
    )

    # --------------------------------------------------------
    # Response
    # --------------------------------------------------------

    return {
        "message": "Login successful",

        "access_token": access_token,

        "token_type": "bearer",

        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "customer_id": customer_id
        }
    }

