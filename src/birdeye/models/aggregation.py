"""Models for Aggregation API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class AggregationSource(BirdEyeModel):
    """An aggregation source entity."""

    aggregation_id: str | None = None
    source_alias: str | None = None
    url: str | None = None
    status: str | None = None


class AddAggregationLinkRequest(BirdEyeModel):
    """Request body for adding an aggregation URL."""

    source_alias: str
    url: str
