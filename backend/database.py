from core.config import settings
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from collections.abc import Generator
from sqlalchemy.orm import Session

engine = create_engine(settings.DATABASE_URL, echo = settings.DEBUG)

SessionLocal = sessionmaker(bind = engine)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()