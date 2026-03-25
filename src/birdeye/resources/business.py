"""Business API resource (13 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.business import (
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
    HierarchyMapping,
    ImpressionsRequest,
    ProfileTab,
    UpdateBusinessRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class BusinessResource(SyncResource):
    """Synchronous business operations."""

    def create(self, *, reseller_id: str, email_id: str, data: CreateBusinessRequest) -> Business:
        """Create a new business under a reseller account."""
        return Business.model_validate(
            self._post(
                "/v1/signup/reseller/subaccount",
                params={"rid": reseller_id, "email_id": email_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def search(
        self,
        *,
        business_number: str,
        search_str: str,
        page_size: int = 25,
        start_index: int = 0,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> BusinessSearchResult:
        """Search for businesses by name or other criteria."""
        body: dict[str, Any] = {"searchStr": search_str, "pageSize": page_size, "startIndex": start_index}
        if sort_by:
            body["sortBy"] = sort_by
        if sort_order:
            body["sortOrder"] = sort_order
        return BusinessSearchResult.model_validate(self._post(f"/v1/business/{business_number}/search", json=body))

    def get(self, *, business_id: str) -> Business:
        """Get a business by ID."""
        return Business.model_validate(self._get(f"/v1/business/{business_id}"))

    def update(self, *, business_id: str, data: UpdateBusinessRequest) -> Business:
        """Update an existing business's details."""
        return Business.model_validate(
            self._put(f"/v1/business/{business_id}", json=data.model_dump(by_alias=True, exclude_none=True))
        )

    def delete(self, *, business_id: str) -> None:
        """Delete a business by ID."""
        self._delete(f"/v1/business/{business_id}")

    def update_status(self, *, business_id: str, status: str) -> None:
        """Update the status of a business."""
        self._put(f"/v1/business/{business_id}/status", params={"astatus": status})

    def get_children(self, *, parent_id: str) -> list[Business]:
        """Get all child businesses for a parent business."""
        data = self._get("/v1/business/child/all", params={"pid": parent_id})
        if isinstance(data, list):
            return [Business.model_validate(item) for item in data]  # type: ignore[misc]
        return []

    def update_profile_tabs(self, *, business_id: str, tabs: list[ProfileTab]) -> None:
        """Update the profile tab configuration for a business."""
        self._post(
            "/v1/business/tabs",
            params={"businessId": business_id},
            json={"profileTabs": [t.model_dump(by_alias=True) for t in tabs]},
        )

    def get_hierarchy(self, *, business_id: str) -> Any:
        """Get the hierarchy mapping for a business."""
        return self._get(f"/v1/business/{business_id}/hierarchy")

    def update_hierarchy(self, *, business_id: str, data: HierarchyMapping) -> None:
        """Update the hierarchy location mapping for a business."""
        self._post(
            f"/v1/business/business-hierarchy/location/update-mapping/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_custom_card(self, *, business_number: str) -> Any:
        """Get the custom card for a business profile."""
        return self._get(f"/v1/business/{business_number}/profile/customcard")

    def get_timezones(self, *, business_number: str) -> Any:
        """Get available timezones for a business."""
        return self._get(f"/v1/business/{business_number}/timezones")

    def get_impressions(self, *, business_number: str, data: ImpressionsRequest) -> Any:
        """Get Birdeye impression data for a business."""
        return self._post(
            f"/v1/business/{business_number}/birdeye/impressions", json=data.model_dump(by_alias=True, exclude_none=True)
        )


class AsyncBusinessResource(AsyncResource):
    """Asynchronous business operations."""

    async def create(self, *, reseller_id: str, email_id: str, data: CreateBusinessRequest) -> Business:
        """Create a new business under a reseller account."""
        return Business.model_validate(
            await self._post(
                "/v1/signup/reseller/subaccount",
                params={"rid": reseller_id, "email_id": email_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def search(
        self,
        *,
        business_number: str,
        search_str: str,
        page_size: int = 25,
        start_index: int = 0,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> BusinessSearchResult:
        """Search for businesses by name or other criteria."""
        body: dict[str, Any] = {"searchStr": search_str, "pageSize": page_size, "startIndex": start_index}
        if sort_by:
            body["sortBy"] = sort_by
        if sort_order:
            body["sortOrder"] = sort_order
        return BusinessSearchResult.model_validate(await self._post(f"/v1/business/{business_number}/search", json=body))

    async def get(self, *, business_id: str) -> Business:
        """Get a business by ID."""
        return Business.model_validate(await self._get(f"/v1/business/{business_id}"))

    async def update(self, *, business_id: str, data: UpdateBusinessRequest) -> Business:
        """Update an existing business's details."""
        return Business.model_validate(
            await self._put(f"/v1/business/{business_id}", json=data.model_dump(by_alias=True, exclude_none=True))
        )

    async def delete(self, *, business_id: str) -> None:
        """Delete a business by ID."""
        await self._delete(f"/v1/business/{business_id}")

    async def update_status(self, *, business_id: str, status: str) -> None:
        """Update the status of a business."""
        await self._put(f"/v1/business/{business_id}/status", params={"astatus": status})

    async def get_children(self, *, parent_id: str) -> list[Business]:
        """Get all child businesses for a parent business."""
        data = await self._get("/v1/business/child/all", params={"pid": parent_id})
        if isinstance(data, list):
            return [Business.model_validate(item) for item in data]  # type: ignore[misc]
        return []

    async def update_profile_tabs(self, *, business_id: str, tabs: list[ProfileTab]) -> None:
        """Update the profile tab configuration for a business."""
        await self._post(
            "/v1/business/tabs",
            params={"businessId": business_id},
            json={"profileTabs": [t.model_dump(by_alias=True) for t in tabs]},
        )

    async def get_hierarchy(self, *, business_id: str) -> Any:
        """Get the hierarchy mapping for a business."""
        return await self._get(f"/v1/business/{business_id}/hierarchy")

    async def update_hierarchy(self, *, business_id: str, data: HierarchyMapping) -> None:
        """Update the hierarchy location mapping for a business."""
        await self._post(
            f"/v1/business/business-hierarchy/location/update-mapping/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_custom_card(self, *, business_number: str) -> Any:
        """Get the custom card for a business profile."""
        return await self._get(f"/v1/business/{business_number}/profile/customcard")

    async def get_timezones(self, *, business_number: str) -> Any:
        """Get available timezones for a business."""
        return await self._get(f"/v1/business/{business_number}/timezones")

    async def get_impressions(self, *, business_number: str, data: ImpressionsRequest) -> Any:
        """Get Birdeye impression data for a business."""
        return await self._post(
            f"/v1/business/{business_number}/birdeye/impressions", json=data.model_dump(by_alias=True, exclude_none=True)
        )
