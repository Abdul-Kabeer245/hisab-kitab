from models.base_model import Base
from models.mixins import IdMixin, TimeStampMixin
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Numeric, text, UniqueConstraint
from decimal import Decimal
from enums.account import AccountType


class Account(Base, IdMixin, TimeStampMixin):
    __tablename__ = "accounts"

    name: Mapped[str] = mapped_column(String(255), index=True, nullable = False, comment="Name of the account, e.g., 'Savings Account', 'Checking Account', etc.")
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True, comment="Foreign key to the users table, indicating the user who owns this account.")
    account_type: Mapped[AccountType] = mapped_column(String(20), nullable=False, index=True, comment="Indicating the type of this account.")
    opening_balance: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0.00"), nullable=False, server_default=text("0"), comment="Opening balance of the account.")
    currency: Mapped[str] = mapped_column(String(3), default="PKR", server_default=text("'PKR'"), nullable=False, comment="Currency of the account, e.g., 'USD', 'EUR', 'PKR', etc.")
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False, server_default=text("true"), comment="Indicates whether the account is active or not.")

    user: Mapped["User"] = relationship("User", back_populates="accounts")
    __table_args__=(UniqueConstraint('user_id', 'name' , name="uq_accounts_user_id_name"),)