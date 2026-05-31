from __future__ import annotations

from typing import Any

import httpx


def format_api_error(exc: Exception) -> str:
    if not isinstance(exc, httpx.HTTPStatusError):
        return str(exc)

    detail = _extract_detail(exc.response)
    if detail:
        return detail
    return f"API trả về lỗi HTTP {exc.response.status_code}."


def _extract_detail(response: httpx.Response) -> str | None:
    try:
        payload: Any = response.json()
    except ValueError:
        return None

    if isinstance(payload, dict):
        detail = payload.get("detail")
        if isinstance(detail, str) and detail.strip():
            return detail.strip()
        if isinstance(detail, list):
            messages = [
                str(item.get("msg") or "").strip()
                for item in detail
                if isinstance(item, dict) and item.get("msg")
            ]
            if messages:
                return "; ".join(messages)
    return None
