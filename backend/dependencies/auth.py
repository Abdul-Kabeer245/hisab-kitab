from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from models.user import User
from security.tokens import decode_access_token
from repositories import user as user_repo
from database import get_db
from sqlalchemy.orm import Session

oauth2_scheme = OAuth2PasswordBearer(tokenUrl = "/users/login")

def _unauthorized_exception() -> HTTPException:
    return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"})

def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)) -> User:
    payload = decode_access_token(token)
    if payload is None:
        raise _unauthorized_exception()

    user_id = payload.get("sub")
    if user_id is None:
        raise _unauthorized_exception()

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise _unauthorized_exception() from None

    user = user_repo.get_by_id(db, user_id)
    if user is None or not user.is_active:
        raise _unauthorized_exception()

    return user