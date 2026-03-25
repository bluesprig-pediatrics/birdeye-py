"""Models for User API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class User(BirdEyeModel):
    """A BirdEye user entity."""

    user_id: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    user_email_id: str | None = None
    phone: str | None = None
    user_role: str | None = None
    status: str | None = None


class CreateUserRequest(BirdEyeModel):
    """Request body for creating a user."""

    first_name: str
    last_name: str
    user_email_id: str
    phone: str | None = None
    user_role: str | None = None
    send_invite: bool | None = None


class UpdateUserRequest(BirdEyeModel):
    """Request body for updating a user."""

    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None
    user_role: str | None = None
