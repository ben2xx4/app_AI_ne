from __future__ import annotations

from scripts.smoke_ui_browser import build_smoke_plan


def test_ui_smoke_plan_covers_four_workspaces() -> None:
    plan = build_smoke_plan("http://127.0.0.1:8501/")

    assert plan["url"] == "http://127.0.0.1:8501"
    assert plan["workspaces"] == ["Tổng quan", "Trợ lý AI", "Explorer", "Hệ thống"]
    assert "Explorer" in plan["required_texts"]
