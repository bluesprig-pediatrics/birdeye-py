"""Competitor AI API resource (2 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.competitor_ai import (
    CompetitorAIReviewMetricsRequest,
    CompetitorAIReviewRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class CompetitorAIResource(SyncResource):
    """Synchronous competitor AI operations."""

    def get_reviews(
        self,
        *,
        data: CompetitorAIReviewRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """Get competitor reviews from the AI competitive intelligence service."""
        params: dict[str, Any] = {}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return self._post(
            "/v1/competitors/review",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_metrics(
        self,
        *,
        data: CompetitorAIReviewMetricsRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """Get competitor review metrics from the AI competitive intelligence service."""
        params: dict[str, Any] = {}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return self._post(
            "/v1/competitors/review/metrics",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncCompetitorAIResource(AsyncResource):
    """Asynchronous competitor AI operations."""

    async def get_reviews(
        self,
        *,
        data: CompetitorAIReviewRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """Get competitor reviews from the AI competitive intelligence service."""
        params: dict[str, Any] = {}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return await self._post(
            "/v1/competitors/review",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_metrics(
        self,
        *,
        data: CompetitorAIReviewMetricsRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """Get competitor review metrics from the AI competitive intelligence service."""
        params: dict[str, Any] = {}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return await self._post(
            "/v1/competitors/review/metrics",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
