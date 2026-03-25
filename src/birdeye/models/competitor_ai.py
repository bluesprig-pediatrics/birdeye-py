"""Models for Competitor AI API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CompetitorAIReviewRequest(BirdEyeModel):
    """Request body for retrieving competitor reviews (AI)."""

    business_numbers: list[int] | None = None
    from_date: str | None = None
    to_date: str | None = None
    sources: list[str] | None = None
    brand_ids: list[int] | None = None
    competitor_location_ids: list[int] | None = None


class CompetitorAIReviewMetricsRequest(BirdEyeModel):
    """Request body for retrieving competitor review metrics (AI)."""

    business_numbers: list[int] | None = None
    from_date: str | None = None
    to_date: str | None = None
    sources: list[str] | None = None
    brand_ids: list[int] | None = None
    competitor_location_ids: list[int] | None = None
