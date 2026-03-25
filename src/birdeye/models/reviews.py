"""Models for Reviews API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class Review(BirdEyeModel):
    """A BirdEye review entity."""

    review_id: str | None = None
    business_id: str | None = None
    rating: int | None = None
    comments: str | None = None
    reviewer_name: str | None = None
    source: str | None = None
    review_date: str | None = None
    status: str | None = None


class ReviewsResult(BirdEyeModel):
    """Paginated reviews result."""

    reviews: list[Review] = []
    total_count: int = 0


class GetReviewsRequest(BirdEyeModel):
    """Request body for getting reviews."""

    from_timestamp: int | None = None
    to_timestamp: int | None = None
    update_from_date: str | None = None
    update_to_date: str | None = None
    sources: list[str] | None = None
    ratings: list[int] | None = None
    search_str: str | None = None
    sub_business_ids: list[int] | None = None
    statuses: list[str] | None = None
    all_child: str | None = None
    tags: list[str] | None = None
    fetch_extra_params: bool | None = None
    need_customer_info: bool | None = None
    fetch_assited_by_details: bool | None = None


class ReviewReplyRequest(BirdEyeModel):
    """Request body for replying to a review."""

    response: str
    is_private_response: bool | None = None


class CreateTagsRequest(BirdEyeModel):
    """Request body for creating tags."""

    tags: list[str]


class TagFilterRequest(BirdEyeModel):
    """Request body for assigning/removing tags on filtered reviews."""

    review_ids: list[str] | None = None
    from_date: str | None = None
    to_date: str | None = None
    update_from_date: str | None = None
    update_to_date: str | None = None
    sources: list[str] | None = None
    ratings: list[int] | None = None
    keywords: list[str] | None = None
    search_str: str | None = None
    sub_business_ids: list[int] | None = None


class RemoveAllTagsRequest(BirdEyeModel):
    """Request body for removing tags from all reviews."""

    tags: list[str]
