from __future__ import annotations

from app.core.text import fold_text

DEFAULT_USER_ID = "demo_user"

TOPIC_ALIASES: dict[str, str] = {
    "bong da": "bong_da",
    "football": "bong_da",
    "the thao": "the_thao",
    "sport": "the_thao",
    "sports": "the_thao",
    "lam dep": "lam_dep",
    "sac dep": "lam_dep",
    "beauty": "lam_dep",
    "suc khoe": "suc_khoe",
    "doi song": "doi_song",
}

TOPIC_LABELS: dict[str, str] = {
    "bong_da": "Bóng đá",
    "the_thao": "Thể thao",
    "lam_dep": "Làm đẹp",
    "suc_khoe": "Sức khỏe",
    "doi_song": "Đời sống",
}

TOPIC_SEARCH_QUERIES: dict[str, list[str]] = {
    "bong_da": ["bóng đá", "football", "v-league", "champions league"],
    "the_thao": ["thể thao", "bóng đá", "tennis", "bóng chuyền"],
    "lam_dep": ["làm đẹp", "sắc đẹp", "da", "chăm sóc da", "thẩm mỹ"],
    "suc_khoe": ["sức khỏe", "y tế", "dinh dưỡng", "bệnh"],
    "doi_song": ["đời sống", "gia đình", "tiêu dùng"],
}


def normalize_topic(value: str) -> str:
    folded = fold_text(value)
    return TOPIC_ALIASES.get(folded, folded.replace(" ", "_"))


def topic_label(topic: str) -> str:
    return TOPIC_LABELS.get(topic, topic.replace("_", " ").title())


def extract_topics(text: str) -> list[str]:
    folded = fold_text(text)
    topics: list[str] = []
    for alias, topic in TOPIC_ALIASES.items():
        if alias in folded and topic not in topics:
            topics.append(topic)
    return topics


def topic_queries(topics: list[str]) -> list[str]:
    queries: list[str] = []
    for topic in topics:
        for query in TOPIC_SEARCH_QUERIES.get(topic, [topic.replace("_", " ")]):
            if query not in queries:
                queries.append(query)
    return queries
