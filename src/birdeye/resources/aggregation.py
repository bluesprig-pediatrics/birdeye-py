"""Aggregation API resource (4 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.aggregation import AddAggregationLinkRequest
from birdeye.resources._base import AsyncResource, SyncResource


class AggregationResource(SyncResource):
    """Synchronous aggregation operations."""

    def get_sources(self, *, business_id: str) -> Any:
        """Get aggregation sources for a business."""
        return self._get(f"/v1/aggregation/business/{business_id}")

    def get_sources_lite(self, *, business_id: str) -> Any:
        """Get a lightweight list of review site aliases for a business."""
        return self._get("/v1/survey/reviewsites-alias", params={"businessId": business_id})

    def add_url(self, *, business_id: str, data: AddAggregationLinkRequest) -> Any:
        """Add an aggregation URL for a business."""
        return self._post(
            f"/v1/aggregation/business/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_url(self, *, business_id: str, aggregation_id: str) -> None:
        """Delete an aggregation URL from a business."""
        self._delete(f"/v1/aggregation/business/{business_id}/aggregation/{aggregation_id}")


class AsyncAggregationResource(AsyncResource):
    """Asynchronous aggregation operations."""

    async def get_sources(self, *, business_id: str) -> Any:
        """Get aggregation sources for a business."""
        return await self._get(f"/v1/aggregation/business/{business_id}")

    async def get_sources_lite(self, *, business_id: str) -> Any:
        """Get a lightweight list of review site aliases for a business."""
        return await self._get("/v1/survey/reviewsites-alias", params={"businessId": business_id})

    async def add_url(self, *, business_id: str, data: AddAggregationLinkRequest) -> Any:
        """Add an aggregation URL for a business."""
        return await self._post(
            f"/v1/aggregation/business/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_url(self, *, business_id: str, aggregation_id: str) -> None:
        """Delete an aggregation URL from a business."""
        await self._delete(f"/v1/aggregation/business/{business_id}/aggregation/{aggregation_id}")
