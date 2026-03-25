"""Models for Subscription API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class SubscriptionAuth(BirdEyeModel):
    """Auth credentials for webhook subscription."""

    username: str | None = None
    password: str | None = None


class CreateSubscriptionRequest(BirdEyeModel):
    """Request body for creating a subscription."""

    webhook_url: str | None = None
    emails: list[str] | None = None
    event_name: str | None = None
    auth: SubscriptionAuth | None = None


class Subscription(BirdEyeModel):
    """A BirdEye subscription entity."""

    subscription_id: str | None = None
    event_name: str | None = None
    webhook_url: str | None = None
    status: str | None = None
