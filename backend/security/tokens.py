from datetime import datetime, timezone, timedelta
from core.config import settings
import jwt


def create_access_token(subject: str|int, expires_minutes: int|None = None) -> str:
    expires_minutes = expires_minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES
    payload = {"sub": str(subject), "exp": datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)}
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm = settings.JWT_ALGORITHM)

def decode_access_token(token: str) -> dict|None:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms = [settings.JWT_ALGORITHM])
        return payload
    except jwt.InvalidTokenError:
        return None