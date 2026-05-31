from __future__ import annotations

from app.ui.flow import (
    CHAT_LOGIN_REQUIRED_MESSAGE,
    apply_chat_auth_guard,
    build_browser_prefill,
    build_browser_prefill_from_item,
    clear_detail_state,
    get_latest_clickable_item,
    is_authenticated_user,
)


def test_build_browser_prefill_keeps_filters() -> None:
    payload = build_browser_prefill(
        "Tin tức",
        keyword="TP.HCM",
        structured_filters={"pipeline_name": "news", "source_name": "vnexpress_rss_tin_moi"},
    )

    assert payload["dataset_title"] == "Tin tức"
    assert payload["keyword"] == "TP.HCM"
    assert payload["structured_filters"]["pipeline_name"] == "news"


def test_build_browser_prefill_from_item_uses_item_context() -> None:
    payload = build_browser_prefill_from_item(
        {
            "dataset_title": "Giao thông",
            "title": "Cấm đường tại trung tâm",
            "explorer_keyword": "Cấm đường tại trung tâm",
            "explorer_filters": {"pipeline_name": "traffic", "location": "TP.HCM"},
        }
    )

    assert payload["dataset_title"] == "Giao thông"
    assert payload["structured_filters"]["location"] == "TP.HCM"


def test_get_latest_clickable_item_returns_latest_assistant_item() -> None:
    messages = [
        {"role": "assistant", "items": []},
        {"role": "assistant", "items": [{"title": "Tin đầu", "kind": "news"}]},
        {"role": "user", "items": []},
        {"role": "assistant", "items": [{"title": "Tin mới hơn", "kind": "news"}]},
    ]

    item = get_latest_clickable_item(messages)

    assert item is not None
    assert item["title"] == "Tin mới hơn"


def test_clear_detail_state_removes_active_detail() -> None:
    state = {
        "active_detail_item": {"title": "Tin đang mở"},
        "active_detail_origin": "dashboard",
    }

    clear_detail_state(state)

    assert state["active_detail_item"] is None
    assert state["active_detail_origin"] is None


def test_chat_auth_guard_redirects_guest_to_login_workspace() -> None:
    state = {
        "auth_user": None,
        "pending_chat_question": "Câu hỏi cũ",
        "pending_chat_request": {"question": "Câu hỏi cũ"},
    }

    allowed = apply_chat_auth_guard(state, question="Tin hot hôm nay là gì?")

    assert allowed is False
    assert state["nav_request"] == "assistant"
    assert state["auth_panel_open"] is True
    assert state["chat_auth_required"] is True
    assert state["auth_feedback"] == ("warning", CHAT_LOGIN_REQUIRED_MESSAGE)
    assert state["pending_chat_question"] is None
    assert state["pending_chat_request"] is None
    assert state["assistant_chat_input"] == "Tin hot hôm nay là gì?"


def test_chat_auth_guard_allows_logged_in_user() -> None:
    state = {
        "auth_user": {"user_id": "user_1", "email": "student@example.com"},
        "chat_auth_required": True,
    }

    allowed = apply_chat_auth_guard(state, question="Giá vàng hôm nay?")

    assert allowed is True
    assert state["chat_auth_required"] is False
    assert is_authenticated_user(state["auth_user"]) is True
