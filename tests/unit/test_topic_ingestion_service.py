from __future__ import annotations

from datetime import UTC, datetime

from app.models import CrawlJob, Source
from app.services.topic_ingestion_service import TopicIngestionService


def test_topic_ingestion_refreshes_missing_topic_source(monkeypatch, db_session_factory) -> None:
    observed: dict[str, object] = {}

    class FakePipeline:
        def __init__(self, *, demo_only: bool, source_names: set[str]) -> None:
            observed["demo_only"] = demo_only
            observed["source_names"] = source_names

        def run(self) -> list:
            return []

    monkeypatch.setattr(
        "app.services.topic_ingestion_service.NewsPipeline",
        FakePipeline,
    )

    with db_session_factory() as db:
        payload = TopicIngestionService(db).refresh_for_query("bóng đá")

    assert payload is not None
    assert payload["topic"] == "bong_da"
    assert payload["refreshed"] is True
    assert observed["demo_only"] is False
    assert observed["source_names"] == {
        "vnexpress_rss_the_thao",
        "dantri_rss_the_thao",
    }


def test_topic_ingestion_skips_refresh_when_source_is_fresh(
    monkeypatch,
    db_session_factory,
) -> None:
    class UnexpectedPipeline:
        def __init__(self, **_: object) -> None:
            raise AssertionError("Khong crawl lai khi source van con moi")

    monkeypatch.setattr(
        "app.services.topic_ingestion_service.NewsPipeline",
        UnexpectedPipeline,
    )

    with db_session_factory() as db:
        source = Source(
            pipeline_name="news",
            source_name="dantri_rss_bat_dong_san",
            source_type="rss",
            category_default="bat_dong_san",
            base_url="https://example.com",
            is_active=True,
        )
        db.add(source)
        db.flush()
        db.add(
            CrawlJob(
                pipeline_name="news",
                source_id=source.id,
                status="success",
                started_at=datetime.now(UTC).replace(tzinfo=None),
                finished_at=datetime.now(UTC).replace(tzinfo=None),
            )
        )
        db.commit()

        payload = TopicIngestionService(db).refresh_for_query("xây dựng")

    assert payload is not None
    assert payload["refreshed"] is False
    assert payload["reason"] == "fresh_enough"


def test_topic_ingestion_ignores_unknown_topic(db_session_factory) -> None:
    with db_session_factory() as db:
        payload = TopicIngestionService(db).refresh_for_query("thiên văn học")

    assert payload is None
