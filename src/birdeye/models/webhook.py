"""Models for Webhook API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class WebhookEvent(BirdEyeModel):
    """A webhook event definition."""

    event_name: str | None = None
    description: str | None = None


class CreateWebhookSubscriptionRequest(BirdEyeModel):
    """Request body for creating a webhook subscription."""

    business_number: str | None = None
    api_key: str | None = None
    events: list[str] | None = None
    endpoint: str | None = None
