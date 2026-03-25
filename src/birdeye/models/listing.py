"""Models for Listing API endpoints."""

from __future__ import annotations

from typing import Any

from birdeye.models._base import BirdEyeModel


class ListingInsightsRequest(BirdEyeModel):
    """Request body for listing insights."""

    business_numbers: list[int] | None = None
    start_date: str | None = None
    end_date: str | None = None
    view_mode: list[str] | None = None


class ListingDatapointsRequest(BirdEyeModel):
    """Request body for listing insights datapoints."""

    business_numbers: list[int] | None = None
    start_date: str | None = None
    end_date: str | None = None
    group_by_type: str | None = None
    view_mode: list[str] | None = None


class ListingKeywordsRequest(BirdEyeModel):
    """Request body for getting Google keywords count."""

    business_numbers: list[int] | None = None
    selected_month: list[str] | None = None
    limit: int | None = None
    start_index: int | None = None
    selectedkeywords: list[str] | None = None
    sortby: str | None = None
    order: str | None = None
    keywords_search: str | None = None


class MenuDetailsRequest(BirdEyeModel):
    """Request body for retrieving menu details."""

    business_numbers: list[int] | None = None


class CreateListingRequest(BirdEyeModel):
    """Request body for creating a listing (generic pass-through)."""

    model_config = BirdEyeModel.model_config

    # Large complex body — accept as-is via extra fields
    pass


class UpdateListingRequest(BirdEyeModel):
    """Request body for updating a listing (generic pass-through)."""

    pass
