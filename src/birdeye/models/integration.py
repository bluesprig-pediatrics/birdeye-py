"""Models for Integration API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class IntegrationProperty(BirdEyeModel):
    """A single integration property key-value pair."""

    property_key: str | None = None
    property_value: str | None = None


class AddBusinessIntegrationMappingRequest(BirdEyeModel):
    """Request body for adding business integration mapping."""

    business_number: int | None = None
    integration_group_id: int | None = None
    active: bool | None = None
    integration_properties: list[IntegrationProperty] | None = None
