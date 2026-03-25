"""Integration API resource (1 endpoint)."""

from __future__ import annotations

from typing import Any

from birdeye.models.integration import AddBusinessIntegrationMappingRequest
from birdeye.resources._base import AsyncResource, SyncResource


class IntegrationResource(SyncResource):
    """Synchronous integration operations."""

    def add_business_integration_mapping(self, *, data: AddBusinessIntegrationMappingRequest) -> Any:
        """Add or update a business integration mapping."""
        return self._put(
            "/v1/integrations/add/businessintegrationmapping",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncIntegrationResource(AsyncResource):
    """Asynchronous integration operations."""

    async def add_business_integration_mapping(self, *, data: AddBusinessIntegrationMappingRequest) -> Any:
        """Add or update a business integration mapping."""
        return await self._put(
            "/v1/integrations/add/businessintegrationmapping",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
