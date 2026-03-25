"""Google Services API resource (6 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.google_services import (
    CreateServiceRequest,
    DeleteServicesRequest,
    GetServicesRequest,
    UpdateServiceRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class GoogleServicesResource(SyncResource):
    """Synchronous Google Services operations."""

    def create_service(self, *, business_id: str, data: CreateServiceRequest) -> Any:
        """Create a new Google service for a business."""
        return self._post(
            "/v1/google-services/service/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_services(
        self,
        *,
        business_id: str,
        data: GetServicesRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """List Google services for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_by is not None:
            params["sortBy"] = sort_by
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return self._post(
            "/v1/google-services/services",
            params=params,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_service(self, *, business_id: str, data: UpdateServiceRequest) -> Any:
        """Update an existing Google service for a business."""
        return self._post(
            "/v1/google-services/service/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_services(self, *, business_id: str, data: DeleteServicesRequest) -> Any:
        """Delete one or more Google services from a business."""
        return self._post(
            "/v1/google-services/service/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_location_mapping(self, *, business_id: str) -> Any:
        """Get the Google services location mapping for a business."""
        return self._get(
            "/v1/google-services/service/location-mapping",
            params={"businessId": business_id},
        )

    def update_location_mapping(self, *, business_id: str, mapping: dict[str, Any]) -> Any:
        """Update the Google services location mapping for a business."""
        return self._post(
            "/v1/google-services/services/location-mapping",
            params={"businessId": business_id},
            json=mapping,
        )


class AsyncGoogleServicesResource(AsyncResource):
    """Asynchronous Google Services operations."""

    async def create_service(self, *, business_id: str, data: CreateServiceRequest) -> Any:
        """Create a new Google service for a business."""
        return await self._post(
            "/v1/google-services/service/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_services(
        self,
        *,
        business_id: str,
        data: GetServicesRequest,
        start_index: int | None = None,
        page_size: int | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> Any:
        """List Google services for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if start_index is not None:
            params["startIndex"] = start_index
        if page_size is not None:
            params["pageSize"] = page_size
        if sort_by is not None:
            params["sortBy"] = sort_by
        if sort_order is not None:
            params["sortOrder"] = sort_order
        return await self._post(
            "/v1/google-services/services",
            params=params,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_service(self, *, business_id: str, data: UpdateServiceRequest) -> Any:
        """Update an existing Google service for a business."""
        return await self._post(
            "/v1/google-services/service/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_services(self, *, business_id: str, data: DeleteServicesRequest) -> Any:
        """Delete one or more Google services from a business."""
        return await self._post(
            "/v1/google-services/service/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_location_mapping(self, *, business_id: str) -> Any:
        """Get the Google services location mapping for a business."""
        return await self._get(
            "/v1/google-services/service/location-mapping",
            params={"businessId": business_id},
        )

    async def update_location_mapping(self, *, business_id: str, mapping: dict[str, Any]) -> Any:
        """Update the Google services location mapping for a business."""
        return await self._post(
            "/v1/google-services/services/location-mapping",
            params={"businessId": business_id},
            json=mapping,
        )
