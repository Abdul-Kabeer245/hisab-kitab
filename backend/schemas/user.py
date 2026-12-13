from pydantic import Field, EmailStr
from datetime import datetime
from schemas.base import BaseSchema

class UserBase(BaseSchema):
    username: str = Field(min_length = 3, max_length = 50, description = "Username must be between 3 and 50 characters")
    full_name: str = Field(min_length=3, max_length = 100, description = "Full Name must be between 3 and 100 characters")
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(min_length = 8, max_length = 128, description = "Password must be between 8 and 128 characters")

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}

class UserLogin(BaseSchema):
    username: str = Field(min_length = 1, description = "Username cannot be empty")
    password: str = Field(min_length = 1, description = "Password cannot be empty")

class Token(BaseSchema):
    access_token: str
    token_type: str = "bearer"