"""Models for Report API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class ReportRequest(BirdEyeModel):
    """Generic report request with common fields."""

    source_aliases: list[str] | None = None
    business_numbers: list[str] | None = None
    days: int | None = None
    months: int | None = None
    start_date: str | None = None
    end_date: str | None = None


class ReviewSiteReportRequest(BirdEyeModel):
    """Report request for review-site based reports."""

    review_sites: list[str] | None = None
    business_numbers: list[str] | None = None
    start_date: str | None = None
    end_date: str | None = None


class ComparisonFilter(BirdEyeModel):
    """Date range for comparison in reports."""

    start_date: str | None = None
    end_date: str | None = None


class ResponseRateReportRequest(BirdEyeModel):
    """Request body for response rate reports."""

    review_sites: list[int] | None = None
    ratings: list[str] | None = None
    business_numbers: list[int] | None = None
    start_date: str | None = None
    end_date: str | None = None
    comparison_filter: ComparisonFilter | None = None


class EmployeeRef(BirdEyeModel):
    """Employee reference for employee-based reports."""

    first_name: str | None = None
    last_name: str | None = None
    phone: str | None = None


class ReviewCountRatingRequest(BirdEyeModel):
    """Request body for review count & rating report."""

    business_numbers: list[int] | None = None
    source_alias: list[str] | None = None
    from_date: str | None = None
    to_date: str | None = None


class ReviewCountRatingByEmployeeRequest(BirdEyeModel):
    """Request body for review count & rating by employee report."""

    business_numbers: list[int] | None = None
    source_alias: list[str] | None = None
    employees: list[EmployeeRef] | None = None
    from_date: str | None = None
    to_date: str | None = None
