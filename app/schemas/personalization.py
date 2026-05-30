from __future__ import annotations

from datetime import datetime

from pydantic import Field

from app.schemas.common import APIModel
from app.schemas.news import NewsItem


class PreferenceItem(APIModel):
    id: int
    user_id: str
    topic: str
    label: str
    keywords: list[str] = Field(default_factory=list)
    source_names: list[str] = Field(default_factory=list)
    is_active: bool
    created_at: datetime | None = None
    updated_at: datetime | None = None


class PreferenceUpdateRequest(APIModel):
    user_id: str = "demo_user"
    topics: list[str] = Field(min_length=1)


class PreferenceFromTextRequest(APIModel):
    user_id: str = "demo_user"
    text: str = Field(min_length=2)


class PreferenceListResponse(APIModel):
    user_id: str
    items: list[PreferenceItem]


class PreferenceRemoveResponse(APIModel):
    user_id: str
    removed: bool


class PersonalizedFeedResponse(APIModel):
    user_id: str
    topics: list[str] = Field(default_factory=list)
    topic_labels: list[str] = Field(default_factory=list)
    items: list[NewsItem]
    updated_at: datetime | None = None
    personalized: bool


class PreferenceRefreshResponse(APIModel):
    user_id: str
    topics: list[str] = Field(default_factory=list)
    source_names: list[str] = Field(default_factory=list)
    summaries: list[dict] = Field(default_factory=list)
