"""Models for Google Services API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CreateServiceRequest(BirdEyeModel):
    """Request body for creating a Google service."""

    name: str | None = None
    currency_code: str | None = None
    price: float | None = None
    description: str | None = None
    group: str | None = None
    duration: int | None = None


class UpdateServiceRequest(BirdEyeModel):
    """Request body for updating a Google service."""

    service_id: str | None = None
    name: str | None = None
    currency_code: str | None = None
    price: float | None = None
    description: str | None = None
    group: str | None = None
    duration: int | None = None


class DeleteServicesRequest(BirdEyeModel):
    """Request body for deleting Google services."""

    service_ids: list[str] | None = None


class GetServicesRequest(BirdEyeModel):
    """Request body for listing Google services."""

    search: str | None = None
