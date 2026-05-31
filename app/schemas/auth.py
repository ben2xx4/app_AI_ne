from __future__ import annotations

from pydantic import EmailStr, Field

from app.schemas.common import APIModel


class RegisterRequest(APIModel):
    email: EmailStr
    display_name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(APIModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class AuthUserResponse(APIModel):
    id: int
    user_id: str
    email: EmailStr
    display_name: str
    is_active: bool
    auth_token: str
