from fastapi import APIRouter, Depends, HTTPException, status
from database import get_db
from schemas.user import UserResponse, UserCreate, Token
from security.password import hash_password, verify_password
from sqlalchemy.orm import Session
from repositories import user as user_repo
from security.tokens import create_access_token
from dependencies.auth import get_current_user
from models.user import User
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix = "/users", tags = ["Users"])

@router.post("/signup", response_model = UserResponse, status_code = status.HTTP_201_CREATED)
def create_user(user_body: UserCreate, db: Session = Depends(get_db)):
    existing_user = user_repo.get_by_username(db, user_body.username)
    if existing_user:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail = "Username taken")

    existing_user = user_repo.get_by_email(db, user_body.email)
    if existing_user:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail = "Email already registered")
    
    hashed_password = hash_password(user_body.password)
    new_user = user_repo.create(db, username = user_body.username, email = user_body.email, full_name = user_body.full_name, hashed_password = hashed_password)
    return new_user    


@router.post("/login", response_model = Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = user_repo.get_by_username(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "Invalid credentials")

    if not user.is_active:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail = "Inactive user")

    token = create_access_token(subject = user.id)
    return Token(access_token = token)

@router.get("/me", response_model = UserResponse)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user