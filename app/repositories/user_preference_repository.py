from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import UserPreference


class UserPreferenceRepository:
    def list_active(self, db: Session, *, user_id: str) -> list[UserPreference]:
        stmt = (
            select(UserPreference)
            .where(UserPreference.user_id == user_id, UserPreference.is_active.is_(True))
            .order_by(UserPreference.topic)
        )
        return list(db.scalars(stmt))

    def upsert(
        self,
        db: Session,
        *,
        user_id: str,
        topic: str,
        keywords: list[str],
        source_names: list[str],
    ) -> UserPreference:
        preference = db.scalar(
            select(UserPreference).where(
                UserPreference.user_id == user_id,
                UserPreference.topic == topic,
            )
        )
        if preference is None:
            preference = UserPreference(user_id=user_id, topic=topic)
        preference.keywords = keywords
        preference.source_names = source_names
        preference.is_active = True
        db.add(preference)
        db.flush()
        return preference

    def deactivate(self, db: Session, *, user_id: str, topic: str) -> bool:
        preference = db.scalar(
            select(UserPreference).where(
                UserPreference.user_id == user_id,
                UserPreference.topic == topic,
            )
        )
        if preference is None:
            return False
        preference.is_active = False
        db.add(preference)
        db.flush()
        return True
