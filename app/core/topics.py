from __future__ import annotations

import re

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
    "xay dung": "xay_dung",
    "bat dong san": "bat_dong_san",
    "nha dat": "bat_dong_san",
    "co phieu": "co_phieu",
    "chung khoan": "chung_khoan",
    "stock": "co_phieu",
    "du lich": "du_lich",
    "travel": "du_lich",
    "giai tri": "giai_tri",
    "showbiz": "giai_tri",
    "cong nghe": "cong_nghe",
    "technology": "cong_nghe",
    "tri tue nhan tao": "ai",
    "artificial intelligence": "ai",
    "ai": "ai",
    "xe": "xe",
    "o to": "o_to",
    "oto": "o_to",
    "xe may": "xe",
    "viec lam": "viec_lam",
    "tuyen dung": "viec_lam",
    "phap luat": "phap_luat",
    "luat phap": "phap_luat",
}

TOPIC_LABELS: dict[str, str] = {
    "bong_da": "Bóng đá",
    "the_thao": "Thể thao",
    "lam_dep": "Làm đẹp",
    "suc_khoe": "Sức khỏe",
    "doi_song": "Đời sống",
    "xay_dung": "Xây dựng",
    "bat_dong_san": "Bất động sản",
    "co_phieu": "Cổ phiếu",
    "chung_khoan": "Chứng khoán",
    "du_lich": "Du lịch",
    "giai_tri": "Giải trí",
    "cong_nghe": "Công nghệ",
    "ai": "AI",
    "xe": "Xe",
    "o_to": "Ô tô",
    "viec_lam": "Việc làm",
    "phap_luat": "Pháp luật",
}

TOPIC_SEARCH_QUERIES: dict[str, list[str]] = {
    "bong_da": ["bóng đá", "football", "v-league", "champions league"],
    "the_thao": ["thể thao", "bóng đá", "tennis", "bóng chuyền"],
    "lam_dep": ["làm đẹp", "sắc đẹp", "da", "chăm sóc da", "thẩm mỹ"],
    "suc_khoe": ["sức khỏe", "y tế", "dinh dưỡng", "bệnh"],
    "doi_song": ["đời sống", "gia đình", "tiêu dùng"],
    "xay_dung": ["xây dựng", "công trình", "vật liệu xây dựng", "dự án"],
    "bat_dong_san": ["bất động sản", "nhà đất", "dự án", "chung cư"],
    "co_phieu": ["cổ phiếu", "chứng khoán", "vn-index", "thị trường"],
    "chung_khoan": ["chứng khoán", "cổ phiếu", "vn-index", "thị trường"],
    "du_lich": ["du lịch", "điểm đến", "khách sạn", "ẩm thực"],
    "giai_tri": ["giải trí", "showbiz", "ca sĩ", "diễn viên", "phim"],
    "cong_nghe": ["công nghệ", "thiết bị", "phần mềm", "internet"],
    "ai": ["ai", "trí tuệ nhân tạo", "chatbot", "mô hình ngôn ngữ"],
    "xe": ["xe", "ô tô", "xe máy", "giao thông"],
    "o_to": ["ô tô", "xe hơi", "xe điện", "thị trường xe"],
    "viec_lam": ["việc làm", "tuyển dụng", "lao động", "tiền lương"],
    "phap_luat": ["pháp luật", "tòa án", "công an", "điều tra"],
}

TOPIC_REFRESH_MINUTES: dict[str, int] = {
    "bong_da": 15,
    "the_thao": 15,
    "lam_dep": 45,
    "suc_khoe": 30,
    "doi_song": 45,
    "xay_dung": 45,
    "bat_dong_san": 30,
    "co_phieu": 15,
    "chung_khoan": 15,
    "du_lich": 45,
    "giai_tri": 30,
    "cong_nghe": 30,
    "ai": 30,
    "xe": 45,
    "o_to": 45,
    "viec_lam": 45,
    "phap_luat": 30,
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
        if re.search(rf"\b{re.escape(alias)}\b", folded) and topic not in topics:
            topics.append(topic)
    return topics


def topic_queries(topics: list[str]) -> list[str]:
    queries: list[str] = []
    for topic in topics:
        for query in TOPIC_SEARCH_QUERIES.get(topic, [topic.replace("_", " ")]):
            if query not in queries:
                queries.append(query)
    return queries


def topic_refresh_minutes(topic: str) -> int:
    return TOPIC_REFRESH_MINUTES.get(topic, 30)
