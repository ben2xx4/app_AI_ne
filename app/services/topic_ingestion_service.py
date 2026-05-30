from __future__ import annotations

from dataclasses import asdict
from datetime import UTC, datetime, timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.topics import normalize_topic, topic_label, topic_refresh_minutes
from app.models import CrawlJob, Source
from app.pipelines.common.source_loader import load_sources_for_pipeline
from app.pipelines.news.pipeline import NewsPipeline


class TopicIngestionService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def refresh_for_query(self, query: str | None) -> dict | None:
        topic = self._resolve_topic(query)
        if not topic:
            return None

        source_names = self._source_names_for_topic(topic)[:2]
        if not source_names:
            return {
                "topic": topic,
                "label": topic_label(topic),
                "source_names": [],
                "refreshed": False,
                "reason": "no_configured_source",
                "summaries": [],
            }

        refresh_minutes = topic_refresh_minutes(topic)
        if self._has_recent_success(source_names, refresh_minutes=refresh_minutes):
            return {
                "topic": topic,
                "label": topic_label(topic),
                "source_names": source_names,
                "refreshed": False,
                "reason": "fresh_enough",
                "summaries": [],
            }

        summaries = [
            asdict(summary)
            for summary in NewsPipeline(demo_only=False, source_names=set(source_names)).run()
        ]
        return {
            "topic": topic,
            "label": topic_label(topic),
            "source_names": source_names,
            "refreshed": True,
            "reason": "stale_or_missing",
            "summaries": summaries,
        }

    @staticmethod
    def _resolve_topic(query: str | None) -> str | None:
        if not query:
            return None
        normalized_topic = normalize_topic(query)
        if normalized_topic in {
            topic
            for source in load_sources_for_pipeline("news")
            for topic in source.extra.get("topic_tags", [])
        }:
            return normalized_topic
        return None

    @staticmethod
    def _source_names_for_topic(topic: str) -> list[str]:
        return [
            source.name
            for source in load_sources_for_pipeline("news")
            if topic in {
                normalize_topic(str(source_topic))
                for source_topic in source.extra.get("topic_tags", [])
            }
        ]

    def _has_recent_success(self, source_names: list[str], *, refresh_minutes: int) -> bool:
        threshold = datetime.now(UTC).replace(tzinfo=None) - timedelta(minutes=refresh_minutes)
        fresh_source_count = self.db.scalar(
            select(func.count(func.distinct(Source.source_name)))
            .select_from(CrawlJob)
            .join(Source, Source.id == CrawlJob.source_id)
            .where(Source.source_name.in_(source_names))
            .where(CrawlJob.status == "success")
            .where(CrawlJob.finished_at >= threshold)
        )
        return fresh_source_count == len(source_names)
