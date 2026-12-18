"""Authentication and user directory endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, LoginResponse, UserSummary
from app.services.audit_service import record_audit_event
from app.services.auth_service import create_access_token, verify_password

router = APIRouter(tags=["auth"])


@router.post("/auth/login", response_model=LoginResponse)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db),
) -> LoginResponse:
    """Authenticate a ClearLoop user with username/password and return a signed JWT."""
    user = db.scalar(select(User).where(User.username == payload.username.strip()))
    if user is None or not user.is_active or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token, expires_in = create_access_token(
        subject=str(user.id),
        username=user.username,
        role=user.role,
    )
    record_audit_event(
        db,
        entity_type="USER",
        entity_id=user.id,
        action="USER_LOGIN",
        actor_type="USER",
        actor_user_id=user.id,
        actor_role=user.role,
        after_state={"username": user.username, "role": user.role},
    )
    db.commit()

    return LoginResponse(
        access_token=token,
        expires_in=expires_in,
        user=UserSummary.model_validate(user),
    )


@router.get("/auth/me", response_model=UserSummary)
def get_me(current_user: User = Depends(get_current_user)) -> UserSummary:
    """Return the currently authenticated user profile."""
    return UserSummary.model_validate(current_user)


@router.get("/users", response_model=list[UserSummary])
def list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[UserSummary]:
    """List active staff accounts for assignment dropdowns and workflow display."""
    _ = current_user
    users = db.scalars(select(User).where(User.is_active.is_(True)).order_by(User.role, User.username)).all()
    return [UserSummary.model_validate(u) for u in users]
