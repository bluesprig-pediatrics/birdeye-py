"""Models for Ticketing API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class TicketCustomerLocation(BirdEyeModel):
    """Location for a ticket customer."""

    city: str | None = None
    state: str | None = None


class TicketCustomer(BirdEyeModel):
    """Customer info for a ticket."""

    email_id: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    location: TicketCustomerLocation | None = None
    phone: str | None = None


class CreateTicketRequest(BirdEyeModel):
    """Request body for creating a ticket."""

    external_id: int | None = None
    assigned_to: str | None = None
    ticket_type: str | None = None
    customer: TicketCustomer | None = None
    description: str | None = None
    source_type: str | None = None


class AddTicketCommentRequest(BirdEyeModel):
    """Request body for adding ticket comments."""

    comment: str | None = None
    ticket_id: str | None = None
    user_email: str | None = None


class TicketUpdateMessage(BirdEyeModel):
    """A single ticket update message."""

    assigned_to: str | None = None
    ticket_id: str | None = None
    ticket_status: str | None = None


class UpdateTicketRequest(BirdEyeModel):
    """Request body for updating a ticket."""

    ticket_update_messages: list[TicketUpdateMessage] | None = None
    user_email: str | None = None


class GetAllTicketsRequest(BirdEyeModel):
    """Request body for getting all ticket data."""

    assignees: list[str] | None = None
    business_numbers: list[int] | None = None
    from_date: int | None = None
    source_aliases: list[str] | None = None
    source_types: list[str] | None = None
    tag_names: list[str] | None = None
    ticket_statuses: list[str] | None = None
    ticket_types: list[str] | None = None
    to_date: int | None = None
