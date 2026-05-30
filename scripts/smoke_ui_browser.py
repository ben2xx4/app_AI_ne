from __future__ import annotations

import argparse
import sys
from pathlib import Path

DEFAULT_WORKSPACE_LABELS = ("Tổng quan", "Trợ lý AI", "Explorer", "Hệ thống")


def build_smoke_plan(base_url: str) -> dict[str, object]:
    clean_url = base_url.rstrip("/")
    return {
        "url": clean_url,
        "workspaces": list(DEFAULT_WORKSPACE_LABELS),
        "required_texts": [
            "Tổng quan",
            "Trợ lý AI",
            "Explorer",
            "Hệ thống",
        ],
    }


def run_smoke(
    *,
    base_url: str,
    screenshot_path: Path | None = None,
    headless: bool = True,
    timeout_ms: int = 30_000,
) -> None:
    try:
        from playwright.sync_api import expect, sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "Chưa cài Playwright. Hãy chạy `pip install playwright` và "
            "`python -m playwright install chromium` trước khi chạy smoke UI."
        ) from exc

    plan = build_smoke_plan(base_url)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        page = browser.new_page(viewport={"width": 1440, "height": 980})
        page.goto(str(plan["url"]), wait_until="networkidle", timeout=timeout_ms)

        for text in plan["required_texts"]:
            expect(page.get_by_text(text, exact=False).first).to_be_visible(timeout=timeout_ms)

        for label in plan["workspaces"]:
            page.get_by_text(label, exact=True).first.click(timeout=timeout_ms)
            expect(page.get_by_text(label, exact=False).first).to_be_visible(timeout=timeout_ms)

        if screenshot_path is not None:
            screenshot_path.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(screenshot_path), full_page=True)

        browser.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Smoke test UI Streamlit bằng Playwright cho 4 workspace chính."
    )
    parser.add_argument("--url", default="http://127.0.0.1:8501")
    parser.add_argument("--headed", action="store_true", help="Mở browser có giao diện.")
    parser.add_argument("--timeout-ms", type=int, default=30_000)
    parser.add_argument("--screenshot", type=Path, default=None)
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    args = parse_args()
    run_smoke(
        base_url=args.url,
        screenshot_path=args.screenshot,
        headless=not args.headed,
        timeout_ms=args.timeout_ms,
    )
    print("UI smoke test pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
