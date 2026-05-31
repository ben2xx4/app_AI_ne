from __future__ import annotations

import httpx

from app.ui.http_errors import format_api_error


def _status_error(status_code: int, payload: dict) -> httpx.HTTPStatusError:
    request = httpx.Request("POST", "http://localhost:8000/auth/register")
    response = httpx.Response(status_code, json=payload, request=request)
    return httpx.HTTPStatusError("request failed", request=request, response=response)


def test_format_api_error_uses_backend_detail() -> None:
    error = _status_error(409, {"detail": "Email đã được đăng ký."})

    assert format_api_error(error) == "Email đã được đăng ký."


def test_format_api_error_supports_validation_messages() -> None:
    error = _status_error(
        422,
        {
            "detail": [
                {"msg": "value is not a valid email address"},
                {"msg": "String should have at least 8 characters"},
            ]
        },
    )

    assert format_api_error(error) == (
        "value is not a valid email address; String should have at least 8 characters"
    )


def test_format_api_error_keeps_non_http_exception_message() -> None:
    assert format_api_error(RuntimeError("API local chưa chạy")) == "API local chưa chạy"
