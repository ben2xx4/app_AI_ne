from __future__ import annotations

from collections.abc import Mapping, MutableMapping
from typing import Any

CHAT_LOGIN_REQUIRED_MESSAGE = "Bạn cần đăng nhập hoặc đăng ký trước khi sử dụng Trợ lý AI."


def build_browser_prefill(
    dataset_title: str,
    *,
    keyword: str = "",
    structured_filters: Mapping[str, str] | None = None,
    sort_label: str = "Mới nhất trước",
) -> dict[str, Any]:
    return {
        "dataset_title": dataset_title,
        "keyword": keyword.strip(),
        "structured_filters": {
            key: value
            for key, value in (structured_filters or {}).items()
            if str(value or "").strip()
        },
        "sort_label": sort_label,
    }


def build_browser_prefill_from_item(item: Mapping[str, Any]) -> dict[str, Any]:
    return build_browser_prefill(
        str(item.get("dataset_title") or "Tin tức"),
        keyword=str(item.get("explorer_keyword") or item.get("title") or "").strip(),
        structured_filters=item.get("explorer_filters") or {},
    )


def build_detail_state(item: Mapping[str, Any], *, origin: str) -> dict[str, Any]:
    return {
        "origin": origin,
        "item": dict(item),
    }


def clear_detail_state(session_state: MutableMapping[str, Any]) -> None:
    session_state["active_detail_item"] = None
    session_state["active_detail_origin"] = None


def get_latest_clickable_item(messages: list[dict[str, Any]]) -> dict[str, Any] | None:
    for message in reversed(messages):
        items = message.get("items") or []
        if items:
            return dict(items[0])
    return None


def is_authenticated_user(auth_user: object) -> bool:
    return isinstance(auth_user, Mapping) and bool(auth_user.get("user_id"))


def apply_chat_auth_guard(
    session_state: MutableMapping[str, Any],
    *,
    question: str | None = None,
) -> bool:
    if is_authenticated_user(session_state.get("auth_user")):
        session_state["chat_auth_required"] = False
        return True

    clean_question = (question or "").strip()
    session_state["nav_request"] = "assistant"
    session_state["auth_panel_open"] = True
    session_state["chat_auth_required"] = True
    session_state["auth_feedback"] = ("warning", CHAT_LOGIN_REQUIRED_MESSAGE)
    session_state["chat_feedback"] = ("warning", CHAT_LOGIN_REQUIRED_MESSAGE)
    session_state["pending_chat_question"] = None
    session_state["pending_chat_request"] = None
    if clean_question:
        session_state["floating_chat_input"] = clean_question
        session_state["assistant_chat_input"] = clean_question
    return False
