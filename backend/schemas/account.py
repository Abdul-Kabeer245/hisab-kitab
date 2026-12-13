from schemas.base import BaseSchema
from pydantic import Field
from enums.account import AccountType
from decimal import Decimal
from datetime import datetime

class AccountBase(BaseSchema):
    name: str = Field(min_length=1, max_length=255, description="Name cannot exceed 255 characters.")
    account_type: AccountType
    opening_balance: Decimal = Field(default = Decimal("0.00"), max_digits=12, decimal_places=2)
    currency: str = Field(default = "PKR", min_length=3, max_length=3)

class AccountCreate(AccountBase):
    pass

class AccountUpdate(BaseSchema):
    name: str|None = Field(default=None, min_length=1, max_length=255)
    account_type: AccountType|None = None
    currency: str|None = Field(default=None, min_length=3, max_length=3)
    is_active: bool|None = None

class AccountResponse(AccountBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime