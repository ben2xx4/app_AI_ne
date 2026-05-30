from __future__ import annotations

from app.core.text import fold_text
from app.services.chat_service import ChatService
from app.services.personalization_service import PersonalizationService


def test_personalization_service_saves_topic_sources(seeded_db) -> None:
    with seeded_db() as db:
        payload = PersonalizationService(db).set_preferences(
            topics=["bóng đá", "làm đẹp"],
        )

    topics = {item["topic"] for item in payload["items"]}
    assert topics == {"bong_da", "lam_dep"}

    source_names = {
        source_name
        for item in payload["items"]
        for source_name in item["source_names"]
    }
    assert "dantri_rss_the_thao" in source_names
    assert "vnexpress_rss_suc_khoe" in source_names


def test_personalized_feed_marks_response_as_personalized(seeded_db) -> None:
    with seeded_db() as db:
        service = PersonalizationService(db)
        service.set_preferences(topics=["thể thao"])
        payload = service.get_feed(limit=3)

    assert payload["personalized"] is True
    assert payload["topics"] == ["the_thao"]
    assert payload["topic_labels"] == ["Thể thao"]
    assert "items" in payload


def test_chat_can_save_user_preferences(seeded_db) -> None:
    with seeded_db() as db:
        payload = ChatService(db).answer_question("Tôi quan tâm bóng đá, thể thao, làm đẹp")

    assert payload["intent"] == "preference_update"
    assert payload["tool_called"] == "set_user_preferences"
    assert "da luu so thich" in fold_text(payload["answer"])
    assert {item["topic"] for item in payload["data"]["items"]} == {
        "bong_da",
        "the_thao",
        "lam_dep",
    }
