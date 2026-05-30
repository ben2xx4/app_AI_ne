from __future__ import annotations

from dataclasses import asdict

from sqlalchemy.orm import Session

from app.core.topics import (
    DEFAULT_USER_ID,
    extract_topics,
    normalize_topic,
    topic_label,
    topic_queries,
)
from app.pipelines.common.source_loader import load_sources_for_pipeline
from app.pipelines.news.pipeline import NewsPipeline
from app.repositories.user_preference_repository import UserPreferenceRepository
from app.services.helpers import load_source_name_map
from app.services.news_service import NewsService


class PersonalizationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = UserPreferenceRepository()
        self.news_service = NewsService(db)

    def set_preferences(self, *, user_id: str = DEFAULT_USER_ID, topics: list[str]) -> dict:
        normalized_topics = self._normalize_topics(topics)
        items = []
        for topic in normalized_topics:
            source_names = self._source_names_for_topics([topic])
            keywords = topic_queries([topic])
            row = self.repo.upsert(
                self.db,
                user_id=user_id,
                topic=topic,
                keywords=keywords,
                source_names=source_names,
            )
            items.append(self._preference_payload(row))
        self.db.commit()
        return {"user_id": user_id, "items": items}

    def set_preferences_from_text(
        self,
        *,
        user_id: str = DEFAULT_USER_ID,
        text: str,
    ) -> dict:
        return self.set_preferences(user_id=user_id, topics=extract_topics(text))

    def list_preferences(self, *, user_id: str = DEFAULT_USER_ID) -> dict:
        rows = self.repo.list_active(self.db, user_id=user_id)
        return {"user_id": user_id, "items": [self._preference_payload(row) for row in rows]}

    def remove_preference(self, *, user_id: str = DEFAULT_USER_ID, topic: str) -> dict:
        removed = self.repo.deactivate(
            self.db,
            user_id=user_id,
            topic=normalize_topic(topic),
        )
        self.db.commit()
        return {"user_id": user_id, "removed": removed}

    def get_feed(self, *, user_id: str = DEFAULT_USER_ID, limit: int = 10) -> dict:
        preferences = self.repo.list_active(self.db, user_id=user_id)
        topics = [row.topic for row in preferences]
        source_names = {
            source_name
            for row in preferences
            for source_name in (row.source_names or [])
        }
        if not topics:
            payload = self.news_service.get_hot_news(limit=limit)
            payload["user_id"] = user_id
            payload["topics"] = []
            payload["personalized"] = False
            return payload

        rows = self.news_service.repo.get_recent_articles(
            self.db,
            hours=24 * 30,
            limit=max(limit * 30, 300),
        )
        source_map = load_source_name_map(self.db, [row.source_id for row in rows])
        queries = topic_queries(topics)
        filtered_rows = [
            row
            for row in rows
            if source_map.get(row.source_id or -1) in source_names
            and any(self.news_service._matches_hot_news_query(row, query) for query in queries)
        ]
        payload = self.news_service._build_payload(filtered_rows[:limit])
        items = payload["items"]
        updated_at = max(
            (item["published_at"] for item in items if item["published_at"]),
            default=None,
        )
        return {
            "user_id": user_id,
            "topics": topics,
            "topic_labels": [topic_label(topic) for topic in topics],
            "items": items,
            "updated_at": updated_at,
            "personalized": True,
        }

    def refresh_preferences(
        self,
        *,
        user_id: str = DEFAULT_USER_ID,
        demo_only: bool = False,
    ) -> dict:
        preferences = self.repo.list_active(self.db, user_id=user_id)
        topics = [row.topic for row in preferences]
        source_names = self._source_names_for_topics(topics)
        if not source_names:
            return {
                "user_id": user_id,
                "topics": topics,
                "source_names": [],
                "summaries": [],
            }

        pipeline = NewsPipeline(demo_only=demo_only, source_names=set(source_names))
        summaries = [asdict(summary) for summary in pipeline.run()]
        return {
            "user_id": user_id,
            "topics": topics,
            "source_names": source_names,
            "summaries": summaries,
        }

    def _normalize_topics(self, topics: list[str]) -> list[str]:
        normalized: list[str] = []
        for topic in topics:
            normalized_topic = normalize_topic(topic)
            if normalized_topic and normalized_topic not in normalized:
                normalized.append(normalized_topic)
        return normalized

    def _source_names_for_topics(self, topics: list[str]) -> list[str]:
        normalized_topics = set(self._normalize_topics(topics))
        source_names: list[str] = []
        for source in load_sources_for_pipeline("news"):
            source_topics = {
                normalize_topic(str(topic))
                for topic in source.extra.get("topic_tags", [])
            }
            if normalized_topics & source_topics and source.name not in source_names:
                source_names.append(source.name)
        return source_names

    def _preference_payload(self, row) -> dict:
        return {
            "id": row.id,
            "user_id": row.user_id,
            "topic": row.topic,
            "label": topic_label(row.topic),
            "keywords": row.keywords or [],
            "source_names": row.source_names or [],
            "is_active": row.is_active,
            "created_at": row.created_at,
            "updated_at": row.updated_at,
        }
