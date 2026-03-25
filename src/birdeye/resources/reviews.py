"""Reviews API resource (9 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.reviews import (
    CreateTagsRequest,
    GetReviewsRequest,
    RemoveAllTagsRequest,
    ReviewReplyRequest,
    ReviewsResult,
    TagFilterRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class ReviewsResource(SyncResource):
    """Synchronous reviews operations."""

    def get_reviews(
        self,
        *,
        business_id: str,
        sindex: int | None = None,
        count: int | None = None,
        include_non_aggregated: bool | None = None,
        data: GetReviewsRequest | None = None,
    ) -> ReviewsResult:
        """Get paginated reviews for a business."""
        params: dict[str, Any] = {}
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if include_non_aggregated is not None:
            params["includeNonAggregatedReviews"] = include_non_aggregated
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return ReviewsResult.model_validate(self._post(f"/v1/review/businessId/{business_id}", params=params or None, json=body))

    def get_summary(self, *, business_id: str, statuses: str | None = None) -> Any:
        """Get the review summary for a business."""
        params: dict[str, Any] = {}
        if statuses:
            params["statuses"] = statuses
        return self._get(f"/v1/review/businessid/{business_id}/summary", params=params or None)

    def reply(self, *, business_number: str, review_id: str, data: ReviewReplyRequest) -> Any:
        """Post a reply to a review."""
        return self._put(
            f"/v1/review/reply/business/{business_number}/review/{review_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def create_tags(self, *, business_id: str, data: CreateTagsRequest) -> Any:
        """Create new review tags for a business."""
        return self._post(
            "/v1/tag",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_tag(self, *, business_id: str, tagname: str) -> None:
        """Delete a review tag from a business."""
        self._delete(f"/v1/tag/{tagname}", params={"businessId": business_id})

    def get_all_tags(self, *, business_id: str) -> Any:
        """Get all review tags for a business."""
        return self._get("/v1/tag/all", params={"businessId": business_id})

    def assign_tags(self, *, bid: str, tag: str, data: TagFilterRequest) -> Any:
        """Assign a tag to filtered reviews."""
        return self._post(
            "/v1/tag/add/review",
            params={"bid": bid, "tag": tag},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def remove_tags(self, *, bid: str, tag: str, data: TagFilterRequest) -> Any:
        """Remove a tag from filtered reviews."""
        return self._post(
            "/v1/tag/remove/review",
            params={"bid": bid, "tag": tag},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def remove_all_tags(self, *, bid: str, data: RemoveAllTagsRequest) -> Any:
        """Remove all specified tags from reviews."""
        return self._post(
            "/v1/tag/remove/all/review",
            params={"bid": bid},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncReviewsResource(AsyncResource):
    """Asynchronous reviews operations."""

    async def get_reviews(
        self,
        *,
        business_id: str,
        sindex: int | None = None,
        count: int | None = None,
        include_non_aggregated: bool | None = None,
        data: GetReviewsRequest | None = None,
    ) -> ReviewsResult:
        """Get paginated reviews for a business."""
        params: dict[str, Any] = {}
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if include_non_aggregated is not None:
            params["includeNonAggregatedReviews"] = include_non_aggregated
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return ReviewsResult.model_validate(
            await self._post(f"/v1/review/businessId/{business_id}", params=params or None, json=body)
        )

    async def get_summary(self, *, business_id: str, statuses: str | None = None) -> Any:
        """Get the review summary for a business."""
        params: dict[str, Any] = {}
        if statuses:
            params["statuses"] = statuses
        return await self._get(f"/v1/review/businessid/{business_id}/summary", params=params or None)

    async def reply(self, *, business_number: str, review_id: str, data: ReviewReplyRequest) -> Any:
        """Post a reply to a review."""
        return await self._put(
            f"/v1/review/reply/business/{business_number}/review/{review_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def create_tags(self, *, business_id: str, data: CreateTagsRequest) -> Any:
        """Create new review tags for a business."""
        return await self._post(
            "/v1/tag",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_tag(self, *, business_id: str, tagname: str) -> None:
        """Delete a review tag from a business."""
        await self._delete(f"/v1/tag/{tagname}", params={"businessId": business_id})

    async def get_all_tags(self, *, business_id: str) -> Any:
        """Get all review tags for a business."""
        return await self._get("/v1/tag/all", params={"businessId": business_id})

    async def assign_tags(self, *, bid: str, tag: str, data: TagFilterRequest) -> Any:
        """Assign a tag to filtered reviews."""
        return await self._post(
            "/v1/tag/add/review",
            params={"bid": bid, "tag": tag},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def remove_tags(self, *, bid: str, tag: str, data: TagFilterRequest) -> Any:
        """Remove a tag from filtered reviews."""
        return await self._post(
            "/v1/tag/remove/review",
            params={"bid": bid, "tag": tag},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def remove_all_tags(self, *, bid: str, data: RemoveAllTagsRequest) -> Any:
        """Remove all specified tags from reviews."""
        return await self._post(
            "/v1/tag/remove/all/review",
            params={"bid": bid},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
