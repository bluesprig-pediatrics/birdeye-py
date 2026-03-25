"""Models for Insight AI API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class InsightExperienceRequest(BirdEyeModel):
    """Request body for insight experience endpoints."""

    review_sources: list[str] | None = None
    ratings: list[str] | None = None
    business_numbers: list[int] | None = None
    start_date: str | None = None
    end_date: str | None = None
