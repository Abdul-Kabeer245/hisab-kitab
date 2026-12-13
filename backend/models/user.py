from models.base_model import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, text
from models.mixins import IdMixin, TimeStampMixin


class User(Base, IdMixin, TimeStampMixin):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    full_name: Mapped[str] = mapped_column(String(100), nullable = False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False, server_default=text("true"))

    accounts: Mapped[list["Account"]] = relationship("Account", back_populates="user", cascade="all, delete-orphan", passive_deletes=True)

    def __repr__(self)->str:
        return f"<User id={self.id} email={self.email} username={self.username}>"