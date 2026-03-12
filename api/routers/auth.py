from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database.db import get_user_by_email, create_user as db_create_user
from auth.auth import hash_password, verify_password, is_valid_email

router = APIRouter()

class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: str
    password: str
    confirm_password: str
    short_term_goal: str = ""
    long_term_goal: str = ""

@router.post("/login")
def login(req: LoginRequest):
    email = req.email.lower().strip()
    if not email or not req.password:
        raise HTTPException(status_code=400, detail="Email and password required.")
        
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials.")
        
    if not verify_password(req.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid credentials.")
        
    return {
        "user_id": user["id"],
        "email": user["email"],
        "message": f"Welcome back, {user['email']}!"
    }

@router.post("/register")
def register(req: RegisterRequest):
    email = req.email.lower().strip()
    if not email or not is_valid_email(email):
        raise HTTPException(status_code=400, detail="Valid email required.")
    if not req.password:
        raise HTTPException(status_code=400, detail="Password required.")
    if req.password != req.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match.")
    if len(req.password) < 6:
        raise HTTPException(status_code=400, detail="Password must be at least 6 characters.")
        
    if len(req.short_term_goal) > 200 or len(req.long_term_goal) > 200:
        raise HTTPException(status_code=400, detail="Goals must be under 200 characters.")
        
    password_hash = hash_password(req.password)
    success, message = db_create_user(email, password_hash, req.short_term_goal, req.long_term_goal)
    
    if not success:
        raise HTTPException(status_code=400, detail=message)
        
    user = get_user_by_email(email)
    return {
        "user_id": user["id"],
        "email": user["email"],
        "message": message
    }
