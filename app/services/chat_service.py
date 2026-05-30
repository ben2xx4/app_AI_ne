from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from sqlalchemy.orm import Session

from app.agent.fallback_agent import FallbackAgent
from app.agent.gemini_agent import GeminiAgent
from app.agent.openai_agent import OpenAIAgent
from app.core.logging import get_logger
from app.core.settings import get_settings
from app.services.chat_presenter import build_context_chat_response, enrich_chat_response

logger = get_logger(__name__)


class ChatService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def answer_question(
        self,
        question: str,
        *,
        mode: str = "default",
        context_item: Mapping[str, Any] | None = None,
    ) -> dict:
        if mode != "default" and context_item:
            return build_context_chat_response(
                question=question,
                mode=mode,
                context_item=context_item,
            )
        return enrich_chat_response(self._build_agent().answer(question))

    def _build_agent(self):
        provider = get_settings().chat_provider
        if provider == "gemini":
            return GeminiAgent(self.db)
        if provider == "internal":
            return FallbackAgent(self.db)
        if provider == "openai":
            return OpenAIAgent(self.db)

        logger.warning("CHAT_PROVIDER khong hop le: %s, fallback sang OpenAI path", provider)
        return OpenAIAgent(self.db)
