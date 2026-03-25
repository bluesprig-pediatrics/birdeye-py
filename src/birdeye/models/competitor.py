"""Models for Competitor API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CreateCompetitorEnterpriseRequest(BirdEyeModel):
    """Request body for creating a competitor enterprise."""

    business_name: str | None = None
    user_email_id: str | None = None
    country_code: str | None = None
    phone: str | None = None
    zip: str | None = None
    competitor_id: int | None = None
    type: str | None = None


class AggregationUrlRequest(BirdEyeModel):
    """Request body for adding an aggregation URL."""

    source_alias: str | None = None
    url: str | None = None


class CompetitorReviewRequest(BirdEyeModel):
    """Request body for getting competitor reviews."""

    from_date: str | None = None
    to_date: str | None = None
    update_from_date: str | None = None
    update_to_date: str | None = None
    sources: list[str] | None = None
    ratings: list[int] | None = None
    search_str: str | None = None
    sub_business_ids: list[int] | None = None
    statuses: list[str] | None = None


class CompetitorInfo(BirdEyeModel):
    """Competitor item in insight requests."""

    competitor_id: int | None = None
    comp_account_ids: list[int] | None = None


class CompetitorInsightRequest(BirdEyeModel):
    """Request body for competitive insight endpoints."""

    source_type: str | None = None
    sources: list[str] | None = None
    start_date: str | None = None
    end_date: str | None = None
    competitors: list[CompetitorInfo] | None = None
    top_thm: int | None = None
    top_kw: int | None = None
    top_ad: int | None = None
    order_by: str | None = None
    sentiment: int | None = None
