"""Insight AI API resource (2 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.insight_ai import InsightExperienceRequest
from birdeye.resources._base import AsyncResource, SyncResource


class InsightAIResource(SyncResource):
    """Synchronous insight AI operations."""

    def score_benchmark(self, *, data: InsightExperienceRequest) -> Any:
        """Get experience score benchmark data for businesses."""
        return self._post(
            "/v1/insight/experience/scoreBenchmark",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def location_info(self, *, data: InsightExperienceRequest) -> Any:
        """Get experience location info data for businesses."""
        return self._post(
            "/v1/insight/experience/locationInfo",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncInsightAIResource(AsyncResource):
    """Asynchronous insight AI operations."""

    async def score_benchmark(self, *, data: InsightExperienceRequest) -> Any:
        """Get experience score benchmark data for businesses."""
        return await self._post(
            "/v1/insight/experience/scoreBenchmark",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def location_info(self, *, data: InsightExperienceRequest) -> Any:
        """Get experience location info data for businesses."""
        return await self._post(
            "/v1/insight/experience/locationInfo",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
