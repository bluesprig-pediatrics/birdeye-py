"""Campaign API resource (2 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.campaign import (
    CampaignRequestUrlRequest,
    DefaultReviewSourcesRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class CampaignResource(SyncResource):
    """Synchronous campaign operations."""

    def fetch_request_url(self, *, data: CampaignRequestUrlRequest) -> Any:
        """Fetch the campaign request URL for a customer and survey."""
        return self._post(
            "/v1/campaign/external/campaign-request-url",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def set_default_review_sources(self, *, data: DefaultReviewSourcesRequest) -> Any:
        """Set the default review sources for a campaign."""
        return self._post(
            "/v1/campaign/external/default-review-sources",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncCampaignResource(AsyncResource):
    """Asynchronous campaign operations."""

    async def fetch_request_url(self, *, data: CampaignRequestUrlRequest) -> Any:
        """Fetch the campaign request URL for a customer and survey."""
        return await self._post(
            "/v1/campaign/external/campaign-request-url",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def set_default_review_sources(self, *, data: DefaultReviewSourcesRequest) -> Any:
        """Set the default review sources for a campaign."""
        return await self._post(
            "/v1/campaign/external/default-review-sources",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
