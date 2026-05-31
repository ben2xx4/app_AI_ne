from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import User
from app.schemas.chat import ChatQueryRequest, ChatQueryResponse
from app.services.auth_service import AuthService
from app.services.chat_service import ChatService

router = APIRouter()


def require_chat_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    scheme, _, token = (authorization or "").partition(" ")
    if scheme.casefold() != "bearer" or not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bạn cần đăng nhập trước khi sử dụng Trợ lý AI.",
        )
    try:
        return AuthService(db).authenticate_token(token)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc)) from exc


@router.post("/chat/query", response_model=ChatQueryResponse)
def chat_query(
    payload: ChatQueryRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_chat_user),
) -> ChatQueryResponse:
    return ChatQueryResponse(
        **ChatService(db).answer_question(
            payload.question,
            mode=payload.mode,
            context_item=payload.context_item.model_dump() if payload.context_item else None,
        )
    )
