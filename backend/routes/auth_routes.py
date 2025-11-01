from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from models.user_models import UserCreate, UserLogin, UserResponse, Token
from controllers.auth_controller import AuthController
from database.init_db import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])
security = HTTPBearer()

@router.post("/register", response_model=UserResponse)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    return AuthController.register_user(user_data, db)

@router.post("/login", response_model=Token)
async def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """Login user and get access token"""
    return AuthController.login_user(user_data, db)

@router.post("/logout")
async def logout():
    """Logout user (client-side token removal)"""
    return {"message": "Successfully logged out. Please remove the token from client storage."}

@router.get("/me", response_model=UserResponse)
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """Get current user information"""
    return AuthController.get_current_user(credentials.credentials, db)

@router.get("/verify-token")
async def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """Verify if token is valid"""
    try:
        user = AuthController.get_current_user(credentials.credentials, db)
        return {"valid": True, "user": user}
    except HTTPException:
        return {"valid": False}