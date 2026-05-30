from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.topics import DEFAULT_USER_ID
from app.db.session import get_db
from app.schemas.personalization import (
    PersonalizedFeedResponse,
    PreferenceFromTextRequest,
    PreferenceListResponse,
    PreferenceRefreshResponse,
    PreferenceRemoveResponse,
    PreferenceUpdateRequest,
)
from app.services.personalization_service import PersonalizationService

router = APIRouter()


@router.get("/user/preferences", response_model=PreferenceListResponse)
def list_preferences(
    user_id: str = Query(default=DEFAULT_USER_ID),
    db: Session = Depends(get_db),
) -> PreferenceListResponse:
    return PreferenceListResponse(**PersonalizationService(db).list_preferences(user_id=user_id))


@router.post("/user/preferences", response_model=PreferenceListResponse)
def set_preferences(
    payload: PreferenceUpdateRequest,
    db: Session = Depends(get_db),
) -> PreferenceListResponse:
    return PreferenceListResponse(
        **PersonalizationService(db).set_preferences(
            user_id=payload.user_id,
            topics=payload.topics,
        )
    )


@router.post("/user/preferences/from-text", response_model=PreferenceListResponse)
def set_preferences_from_text(
    payload: PreferenceFromTextRequest,
    db: Session = Depends(get_db),
) -> PreferenceListResponse:
    return PreferenceListResponse(
        **PersonalizationService(db).set_preferences_from_text(
            user_id=payload.user_id,
            text=payload.text,
        )
    )


@router.delete("/user/preferences/{topic}", response_model=PreferenceRemoveResponse)
def remove_preference(
    topic: str,
    user_id: str = Query(default=DEFAULT_USER_ID),
    db: Session = Depends(get_db),
) -> PreferenceRemoveResponse:
    return PreferenceRemoveResponse(
        **PersonalizationService(db).remove_preference(user_id=user_id, topic=topic)
    )


@router.get("/user/feed", response_model=PersonalizedFeedResponse)
def get_personalized_feed(
    user_id: str = Query(default=DEFAULT_USER_ID),
    limit: int = Query(default=10, ge=1, le=30),
    db: Session = Depends(get_db),
) -> PersonalizedFeedResponse:
    return PersonalizedFeedResponse(
        **PersonalizationService(db).get_feed(user_id=user_id, limit=limit)
    )


@router.post("/user/preferences/refresh", response_model=PreferenceRefreshResponse)
def refresh_preferences(
    user_id: str = Query(default=DEFAULT_USER_ID),
    demo_only: bool = Query(default=False),
    db: Session = Depends(get_db),
) -> PreferenceRefreshResponse:
    return PreferenceRefreshResponse(
        **PersonalizationService(db).refresh_preferences(
            user_id=user_id,
            demo_only=demo_only,
        )
    )
