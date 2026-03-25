"""Models for Campaign API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CampaignRequestUrlRequest(BirdEyeModel):
    """Request body for fetching campaign request URL."""

    business_id: str | None = None
    customer_id: int | None = None
    survey_id: int | None = None
    template_id: int | None = None
    checkin_id: int | None = None


class DefaultReviewSourcesRequest(BirdEyeModel):
    """Request body for setting default review sources."""

    business_id: str | None = None
    review_sources: list[str] | None = None
