from __future__ import annotations

import pytest

from app.core.auth_tokens import create_auth_token, decode_auth_token


def test_auth_token_round_trip() -> None:
    token = create_auth_token(42, secret="test-secret", issued_at=100)

    assert decode_auth_token(
        token,
        secret="test-secret",
        ttl_seconds=300,
        current_time=200,
    ) == 42


def test_auth_token_rejects_wrong_secret() -> None:
    token = create_auth_token(42, secret="test-secret", issued_at=100)

    with pytest.raises(ValueError, match="không hợp lệ"):
        decode_auth_token(
            token,
            secret="wrong-secret",
            ttl_seconds=300,
            current_time=200,
        )


def test_auth_token_rejects_expired_session() -> None:
    token = create_auth_token(42, secret="test-secret", issued_at=100)

    with pytest.raises(ValueError, match="hết hạn"):
        decode_auth_token(
            token,
            secret="test-secret",
            ttl_seconds=300,
            current_time=401,
        )
