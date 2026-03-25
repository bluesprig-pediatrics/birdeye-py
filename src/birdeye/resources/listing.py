"""Listing API resource (15 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.listing import (
    ListingDatapointsRequest,
    ListingInsightsRequest,
    ListingKeywordsRequest,
    MenuDetailsRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class ListingResource(SyncResource):
    """Synchronous listing operations."""

    def fix(self, *, b_id: str) -> Any:
        """Trigger a listing fix for a business."""
        return self._post("/v1/listing/fix", params={"b_id": b_id})

    def get_status(self, *, business_number: str) -> Any:
        """Get the listing status for a business location."""
        return self._get("/v1/listing/status/location", params={"businessNumber": business_number})

    def get_insights(self, *, business_id: str, data: ListingInsightsRequest) -> Any:
        """Get listing insights for a business."""
        return self._post(
            "/v1/listing/insights",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_datapoints(self, *, business_id: str, report_type: str, data: ListingDatapointsRequest) -> Any:
        """Get listing report datapoints for a business."""
        return self._post(
            f"/v1/listing/report/{report_type}/datapoints",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_gmb_attributes(
        self,
        *,
        business_number: str,
        category_id: str | None = None,
        country_code: str | None = None,
    ) -> Any:
        """Get available GMB attributes for a business."""
        params: dict[str, Any] = {}
        if category_id is not None:
            params["categoryId"] = category_id
        if country_code is not None:
            params["countryCode"] = country_code
        return self._get(f"/v1/listing/{business_number}/gmb-attributes-list", params=params or None)

    def get_apple_attributes(self, *, business_number: str) -> Any:
        """Get available Apple location attributes for a business."""
        return self._get(f"/v1/listing/{business_number}/apple-location-attributes-list")

    def get_apple_action_links(self, *, business_number: str) -> Any:
        """Get Apple action links for a business."""
        return self._get(f"/v1/listing/{business_number}/apple-action-links")

    def get_category_list(
        self,
        *,
        business_number: str,
        source_name: str | None = None,
        country_code: str | None = None,
    ) -> Any:
        """Get available listing categories for a business."""
        params: dict[str, Any] = {}
        if source_name is not None:
            params["sourceName"] = source_name
        if country_code is not None:
            params["countryCode"] = country_code
        return self._get(f"/v1/listing/{business_number}/category-list", params=params or None)

    def create(self, *, business_number: str, json: dict[str, Any]) -> Any:
        """Create a listing for a business."""
        return self._post(f"/v1/listing/{business_number}/create", json=json)

    def update(self, *, business_number: str, json: dict[str, Any]) -> Any:
        """Update a listing for a business."""
        return self._put(f"/v1/listing/{business_number}/update", json=json)

    def get(self, *, business_number: str) -> Any:
        """Get the listing data for a business."""
        return self._get(f"/v1/listing/{business_number}/get")

    def get_more_hours_type(self, *, business_number: str, channel: str | None = None) -> Any:
        """Get more hours type options for a business listing."""
        params = {"channel": channel} if channel else None
        return self._get(f"/v1/listing/{business_number}/more-hours-type", params=params)

    def get_gmb_keywords(self, *, business_number: str, data: ListingKeywordsRequest) -> Any:
        """Get Google keyword counts for a business listing."""
        return self._post(
            f"/v1/listing/{business_number}/gmb/keywords",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def deactivate(self, *, business_number: str) -> Any:
        """Deactivate the listing for a business."""
        return self._post(f"/v1/listing/{business_number}/deactivate")

    def get_menu_details(self, *, data: MenuDetailsRequest) -> Any:
        """Get menu details for specified business numbers."""
        return self._post(
            "/v1/listing/menu-details",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncListingResource(AsyncResource):
    """Asynchronous listing operations."""

    async def fix(self, *, b_id: str) -> Any:
        """Trigger a listing fix for a business."""
        return await self._post("/v1/listing/fix", params={"b_id": b_id})

    async def get_status(self, *, business_number: str) -> Any:
        """Get the listing status for a business location."""
        return await self._get("/v1/listing/status/location", params={"businessNumber": business_number})

    async def get_insights(self, *, business_id: str, data: ListingInsightsRequest) -> Any:
        """Get listing insights for a business."""
        return await self._post(
            "/v1/listing/insights",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_datapoints(self, *, business_id: str, report_type: str, data: ListingDatapointsRequest) -> Any:
        """Get listing report datapoints for a business."""
        return await self._post(
            f"/v1/listing/report/{report_type}/datapoints",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_gmb_attributes(
        self,
        *,
        business_number: str,
        category_id: str | None = None,
        country_code: str | None = None,
    ) -> Any:
        """Get available GMB attributes for a business."""
        params: dict[str, Any] = {}
        if category_id is not None:
            params["categoryId"] = category_id
        if country_code is not None:
            params["countryCode"] = country_code
        return await self._get(f"/v1/listing/{business_number}/gmb-attributes-list", params=params or None)

    async def get_apple_attributes(self, *, business_number: str) -> Any:
        """Get available Apple location attributes for a business."""
        return await self._get(f"/v1/listing/{business_number}/apple-location-attributes-list")

    async def get_apple_action_links(self, *, business_number: str) -> Any:
        """Get Apple action links for a business."""
        return await self._get(f"/v1/listing/{business_number}/apple-action-links")

    async def get_category_list(
        self,
        *,
        business_number: str,
        source_name: str | None = None,
        country_code: str | None = None,
    ) -> Any:
        """Get available listing categories for a business."""
        params: dict[str, Any] = {}
        if source_name is not None:
            params["sourceName"] = source_name
        if country_code is not None:
            params["countryCode"] = country_code
        return await self._get(f"/v1/listing/{business_number}/category-list", params=params or None)

    async def create(self, *, business_number: str, json: dict[str, Any]) -> Any:
        """Create a listing for a business."""
        return await self._post(f"/v1/listing/{business_number}/create", json=json)

    async def update(self, *, business_number: str, json: dict[str, Any]) -> Any:
        """Update a listing for a business."""
        return await self._put(f"/v1/listing/{business_number}/update", json=json)

    async def get(self, *, business_number: str) -> Any:
        """Get the listing data for a business."""
        return await self._get(f"/v1/listing/{business_number}/get")

    async def get_more_hours_type(self, *, business_number: str, channel: str | None = None) -> Any:
        """Get more hours type options for a business listing."""
        params = {"channel": channel} if channel else None
        return await self._get(f"/v1/listing/{business_number}/more-hours-type", params=params)

    async def get_gmb_keywords(self, *, business_number: str, data: ListingKeywordsRequest) -> Any:
        """Get Google keyword counts for a business listing."""
        return await self._post(
            f"/v1/listing/{business_number}/gmb/keywords",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def deactivate(self, *, business_number: str) -> Any:
        """Deactivate the listing for a business."""
        return await self._post(f"/v1/listing/{business_number}/deactivate")

    async def get_menu_details(self, *, data: MenuDetailsRequest) -> Any:
        """Get menu details for specified business numbers."""
        return await self._post(
            "/v1/listing/menu-details",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
