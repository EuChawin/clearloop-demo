"""Pydantic schemas for authentication and user directory responses."""

from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    """Username and password credentials for local/dev JWT authentication."""

    username: str = Field(min_length=1, max_length=100)
    password: str = Field(min_length=1, max_length=200)


class UserSummary(BaseModel):
    """Public profile and RBAC role metadata for an authenticated user."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    username: str
    display_name: str
    email: str
    role: str
    department: str | None = None
    is_active: bool


class LoginResponse(BaseModel):
    """Bearer JWT response returned after successful authentication."""

    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserSummary
