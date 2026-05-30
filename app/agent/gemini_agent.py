from __future__ import annotations

import json
from typing import Any

import httpx
from sqlalchemy.orm import Session

from app.agent.fallback_agent import FallbackAgent
from app.agent.system_prompt import SYSTEM_PROMPT
from app.core.logging import get_logger
from app.core.settings import get_settings

logger = get_logger(__name__)


class GeminiAgent:
    def __init__(self, db: Session) -> None:
        self.settings = get_settings()
        self.fallback = FallbackAgent(db)

    def is_available(self) -> bool:
        return bool(self.settings.gemini_api_key)

    def answer(self, question: str) -> dict[str, Any]:
        grounded_payload = self.fallback.answer(question)
        if not self.is_available():
            return grounded_payload

        try:
            answer_text = self._generate_grounded_answer(question, grounded_payload)
        except Exception as exc:
            logger.warning("Goi Gemini that bai, fallback sang agent noi bo: %s", exc)
            return grounded_payload

        if not answer_text:
            return grounded_payload

        response = dict(grounded_payload)
        response["answer"] = answer_text
        response["intent"] = grounded_payload.get("intent", "gemini_grounded_generation")
        response["data"] = dict(grounded_payload.get("data") or {})
        response["data"]["llm_provider"] = "gemini"
        response["data"]["llm_model"] = self.settings.gemini_model
        return response

    def _generate_grounded_answer(self, question: str, grounded_payload: dict[str, Any]) -> str:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.settings.gemini_model}:generateContent"
        )
        prompt = self._build_prompt(question, grounded_payload)
        response = httpx.post(
            url,
            headers={
                "x-goog-api-key": self.settings.gemini_api_key or "",
                "Content-Type": "application/json",
            },
            json={
                "system_instruction": {"parts": [{"text": SYSTEM_PROMPT.strip()}]},
                "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {
                    "temperature": 0.2,
                    "maxOutputTokens": 700,
                },
            },
            timeout=self.settings.gemini_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        candidates = payload.get("candidates") or []
        if not candidates:
            return ""
        parts = candidates[0].get("content", {}).get("parts") or []
        return "\n".join(str(part.get("text", "")).strip() for part in parts).strip()

    def _build_prompt(self, question: str, grounded_payload: dict[str, Any]) -> str:
        compact_payload = {
            "question": grounded_payload.get("question") or question,
            "intent": grounded_payload.get("intent"),
            "tool_called": grounded_payload.get("tool_called"),
            "answer_nội_bộ": grounded_payload.get("answer"),
            "sources": grounded_payload.get("sources", []),
            "updated_at": str(grounded_payload.get("updated_at") or ""),
            "data": grounded_payload.get("data", {}),
        }
        data_text = json.dumps(compact_payload, ensure_ascii=False, default=str)
        if len(data_text) > 12000:
            data_text = data_text[:12000] + "...[đã cắt bớt]"
        return "\n".join(
            [
                "Hãy trả lời câu hỏi bằng tiếng Việt tự nhiên.",
                "Chỉ dùng dữ liệu JSON nội bộ dưới đây, không bổ sung kiến thức ngoài.",
                "Nếu dữ liệu không đủ, nói rõ là hệ thống chưa có dữ liệu phù hợp.",
                "",
                f"Câu hỏi: {question}",
                "",
                "Dữ liệu nội bộ:",
                data_text,
            ]
        )
