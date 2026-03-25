"""Competitor API resource (10 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.competitor import (
    AggregationUrlRequest,
    CompetitorInsightRequest,
    CompetitorReviewRequest,
    CreateCompetitorEnterpriseRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class CompetitorResource(SyncResource):
    """Synchronous competitor operations."""

    def get_competitor_businesses(self, *, enterprise_business_number: str, is_competitor: bool = True) -> Any:
        """Get competitor businesses for an enterprise account."""
        return self._get(
            f"/v1/business/{enterprise_business_number}/child",
            params={"isCompetitor": is_competitor},
        )

    def get_competitor_child_businesses(self, *, enterprise_competitor_business_id: str, is_competitor: bool = True) -> Any:
        """Get child businesses for an enterprise competitor."""
        return self._get(
            f"/v1/business/{enterprise_competitor_business_id}/child",
            params={"isCompetitor": is_competitor},
        )

    def get_business_competitors(self, *, business_id: str) -> Any:
        """Get all competitors configured for a business."""
        return self._get(f"/v1/business/{business_id}/competitors")

    def create_competitor_enterprise(self, *, business_number: str, data: CreateCompetitorEnterpriseRequest) -> Any:
        """Create a competitor enterprise account."""
        return self._post(
            f"/v1/signup/competitor/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def create_child_business(self, *, business_id: str) -> Any:
        """Create a child business under a competitor account."""
        return self._post(f"/v1/signup/competitor/{business_id}")

    def add_aggregation_url(self, *, comp_account_id: str, business_number: str, data: AggregationUrlRequest) -> Any:
        """Add an aggregation URL for a competitor business."""
        return self._post(
            f"/v1/aggregation/competitor/{comp_account_id}/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_competitor_reviews(
        self,
        *,
        competitor_enterprise_business_id: str,
        data: CompetitorReviewRequest,
        sindex: int | None = None,
        count: int | None = None,
        is_competitor: bool | None = None,
    ) -> Any:
        """Get reviews for a competitor enterprise business."""
        params: dict[str, Any] = {}
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if is_competitor is not None:
            params["isCompetitor"] = is_competitor
        return self._post(
            f"/v1/review/businessId/{competitor_enterprise_business_id}",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_insight_categories(self, *, business_number: str) -> Any:
        """Get competitive insight categories for a business."""
        return self._post(f"/v1/competitors/competitive-insight/categories/{business_number}")

    def get_insight_themes(self, *, business_number: str, data: CompetitorInsightRequest) -> Any:
        """Get competitive insight themes for a business."""
        return self._post(
            f"/v1/competitors/competitive-insight/themes/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_insight_keywords(self, *, business_number: str, data: CompetitorInsightRequest) -> Any:
        """Get competitive insight keywords for a business."""
        return self._post(
            f"/v1/competitors/competitive-insight/keywords/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncCompetitorResource(AsyncResource):
    """Asynchronous competitor operations."""

    async def get_competitor_businesses(self, *, enterprise_business_number: str, is_competitor: bool = True) -> Any:
        """Get competitor businesses for an enterprise account."""
        return await self._get(
            f"/v1/business/{enterprise_business_number}/child",
            params={"isCompetitor": is_competitor},
        )

    async def get_competitor_child_businesses(self, *, enterprise_competitor_business_id: str, is_competitor: bool = True) -> Any:
        """Get child businesses for an enterprise competitor."""
        return await self._get(
            f"/v1/business/{enterprise_competitor_business_id}/child",
            params={"isCompetitor": is_competitor},
        )

    async def get_business_competitors(self, *, business_id: str) -> Any:
        """Get all competitors configured for a business."""
        return await self._get(f"/v1/business/{business_id}/competitors")

    async def create_competitor_enterprise(self, *, business_number: str, data: CreateCompetitorEnterpriseRequest) -> Any:
        """Create a competitor enterprise account."""
        return await self._post(
            f"/v1/signup/competitor/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def create_child_business(self, *, business_id: str) -> Any:
        """Create a child business under a competitor account."""
        return await self._post(f"/v1/signup/competitor/{business_id}")

    async def add_aggregation_url(self, *, comp_account_id: str, business_number: str, data: AggregationUrlRequest) -> Any:
        """Add an aggregation URL for a competitor business."""
        return await self._post(
            f"/v1/aggregation/competitor/{comp_account_id}/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_competitor_reviews(
        self,
        *,
        competitor_enterprise_business_id: str,
        data: CompetitorReviewRequest,
        sindex: int | None = None,
        count: int | None = None,
        is_competitor: bool | None = None,
    ) -> Any:
        """Get reviews for a competitor enterprise business."""
        params: dict[str, Any] = {}
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if is_competitor is not None:
            params["isCompetitor"] = is_competitor
        return await self._post(
            f"/v1/review/businessId/{competitor_enterprise_business_id}",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_insight_categories(self, *, business_number: str) -> Any:
        """Get competitive insight categories for a business."""
        return await self._post(f"/v1/competitors/competitive-insight/categories/{business_number}")

    async def get_insight_themes(self, *, business_number: str, data: CompetitorInsightRequest) -> Any:
        """Get competitive insight themes for a business."""
        return await self._post(
            f"/v1/competitors/competitive-insight/themes/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_insight_keywords(self, *, business_number: str, data: CompetitorInsightRequest) -> Any:
        """Get competitive insight keywords for a business."""
        return await self._post(
            f"/v1/competitors/competitive-insight/keywords/{business_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
