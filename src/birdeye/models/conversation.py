"""Models for Conversation API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class ConversationContact(BirdEyeModel):
    """Contact info for conversation filtering."""

    phone: str | None = None
    email: str | None = None


class Conversation(BirdEyeModel):
    """A BirdEye conversation entity."""

    conversation_id: str | None = None
    business_number: str | None = None
    customer_name: str | None = None
    customer_phone: str | None = None
    customer_email: str | None = None
    channel: str | None = None
    status: str | None = None
    created_date: str | None = None


class ListConversationsRequest(BirdEyeModel):
    """Request body for listing conversations."""

    business_number: str | None = None
    api_key: str | None = None
    start_date: str | None = None
    end_date: str | None = None
    offset: str | None = None
    size: str | None = None
    contact: ConversationContact | None = None
    exclude_campaign_messages: int | None = None
