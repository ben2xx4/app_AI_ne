from __future__ import annotations

import base64
import hashlib
import hmac
import time


def create_auth_token(user_id: int, *, secret: str, issued_at: int | None = None) -> str:
    timestamp = issued_at if issued_at is not None else int(time.time())
    payload = f"{user_id}:{timestamp}".encode()
    signature = hmac.new(secret.encode(), payload, hashlib.sha256).digest()
    return f"{_encode(payload)}.{_encode(signature)}"


def decode_auth_token(
    token: str,
    *,
    secret: str,
    ttl_seconds: int,
    current_time: int | None = None,
) -> int:
    payload_text, separator, signature_text = token.partition(".")
    if not separator:
        raise ValueError("Token đăng nhập không hợp lệ.")

    try:
        payload = _decode(payload_text)
        signature = _decode(signature_text)
        user_id_text, issued_at_text = payload.decode().split(":", 1)
        user_id = int(user_id_text)
        issued_at = int(issued_at_text)
    except (UnicodeDecodeError, ValueError) as exc:
        raise ValueError("Token đăng nhập không hợp lệ.") from exc

    expected_signature = hmac.new(secret.encode(), payload, hashlib.sha256).digest()
    if not hmac.compare_digest(signature, expected_signature):
        raise ValueError("Token đăng nhập không hợp lệ.")

    now = current_time if current_time is not None else int(time.time())
    if issued_at > now + 60 or now - issued_at > ttl_seconds:
        raise ValueError("Phiên đăng nhập đã hết hạn.")
    return user_id


def _encode(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).decode().rstrip("=")


def _decode(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))
