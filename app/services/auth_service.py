from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.auth_tokens import create_auth_token, decode_auth_token
from app.core.passwords import hash_password, verify_password
from app.core.settings import get_settings
from app.models import User
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = UserRepository()

    def register(self, *, email: str, display_name: str, password: str) -> dict:
        normalized_email = self._normalize_email(email)
        if self.repo.get_by_email(self.db, email=normalized_email) is not None:
            raise ValueError("Email đã được đăng ký.")

        user = self.repo.create(
            self.db,
            email=normalized_email,
            display_name=display_name.strip(),
            password_hash=hash_password(password),
        )
        self.db.commit()
        return self._user_payload(user)

    def login(self, *, email: str, password: str) -> dict:
        user = self.repo.get_by_email(self.db, email=self._normalize_email(email))
        if user is None or not user.is_active or not verify_password(password, user.password_hash):
            raise ValueError("Email hoặc mật khẩu không đúng.")
        return self._user_payload(user)

    def authenticate_token(self, token: str) -> User:
        settings = get_settings()
        user_id = decode_auth_token(
            token,
            secret=settings.auth_token_secret,
            ttl_seconds=settings.auth_token_ttl_seconds,
        )
        user = self.repo.get_by_id(self.db, user_id=user_id)
        if user is None or not user.is_active:
            raise ValueError("Tài khoản không còn hoạt động.")
        return user

    def _normalize_email(self, email: str) -> str:
        return email.strip().casefold()

    def _user_payload(self, user: User) -> dict:
        settings = get_settings()
        return {
            "id": user.id,
            "user_id": f"user_{user.id}",
            "email": user.email,
            "display_name": user.display_name,
            "is_active": user.is_active,
            "auth_token": create_auth_token(user.id, secret=settings.auth_token_secret),
        }
