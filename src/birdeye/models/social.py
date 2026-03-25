"""Models for Social API endpoints."""

from __future__ import annotations

from typing import Any

from birdeye.models._base import BirdEyeModel


class SocialMedia(BirdEyeModel):
    """A media item for a social post."""

    type: str | None = None
    media_url: str | None = None


class SocialAdditionalMetaData(BirdEyeModel):
    """Additional metadata for a social post."""

    call_to_action_type: str | None = None
    call_to_action_url: str | None = None


class ScheduleSocialPostRequest(BirdEyeModel):
    """Request body for scheduling a social post."""

    text: str | None = None
    social_site: str | None = None
    sub_business_numbers: list[int] | None = None
    schedule_timestamp: int | None = None
    media: list[SocialMedia] | None = None
    additional_meta_data: SocialAdditionalMetaData | None = None


class EditScheduledPostRequest(BirdEyeModel):
    """Request body for editing a scheduled social post."""

    tracking_id: str
    text: str | None = None
    social_site: str | None = None
    sub_business_numbers: list[int] | None = None
    schedule_timestamp: int | None = None
    media: list[SocialMedia] | None = None
    additional_meta_data: SocialAdditionalMetaData | None = None


class EditPublishedPostRequest(BirdEyeModel):
    """Request body for editing a published social post."""

    tracking_id: str
    text: str | None = None
    social_site: str | None = None
    sub_business_numbers: list[int] | None = None


class DeleteSocialPostRequest(BirdEyeModel):
    """Request body for deleting a social post."""

    tracking_id: str
    sub_business_numbers: list[int] | None = None


class SocialComparisonFilter(BirdEyeModel):
    """Date range for comparison in social performance report."""

    start_date: str | None = None
    end_date: str | None = None


class SocialPerformanceReportRequest(BirdEyeModel):
    """Request body for social open URL performance report."""

    start_date: str | None = None
    end_date: str | None = None
    source_names: list[str] | None = None
    business_numbers: list[Any] | None = None
    comparison_filter: SocialComparisonFilter | None = None
    page: int | None = None
    size: int | None = None
