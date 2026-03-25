"""Custom Fields API resource (7 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.custom_fields import (
    AssociateCustomFieldRequest,
    CreateCustomCardRequest,
    CreateCustomFieldRequest,
    CustomField,
    CustomFieldListRequest,
    UpdateCustomFieldRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class CustomFieldsResource(SyncResource):
    """Synchronous custom fields operations."""

    def create(self, *, data: CreateCustomFieldRequest) -> Any:
        """Create a new custom field."""
        return self._post(
            "/v1/business/public/custom-fields/create",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update(self, *, field_id: str, data: UpdateCustomFieldRequest) -> Any:
        """Update an existing custom field by ID."""
        return self._put(
            f"/v1/business/public/custom-fields/update/{field_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get(self, *, field_id: str, location_biz_number: str | None = None) -> CustomField:
        """Get a custom field by ID."""
        params: dict[str, Any] = {}
        if location_biz_number:
            params["locationBizNumber"] = location_biz_number
        return CustomField.model_validate(self._get(f"/v1/business/public/custom-fields/get/{field_id}", params=params or None))

    def list(self, *, location_biz_number: str | None = None, data: CustomFieldListRequest | None = None) -> Any:
        """List custom fields with optional filtering and pagination."""
        params: dict[str, Any] = {}
        if location_biz_number:
            params["locationBizNumber"] = location_biz_number
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post(
            "/v1/business/public/custom-fields/getList",
            params=params or None,
            json=body,
        )

    def delete(self, *, field_id: str) -> None:
        """Delete a custom field by ID."""
        self._delete(f"/v1/business/public/custom-fields/delete/{field_id}")

    def associate(self, *, data: AssociateCustomFieldRequest) -> Any:
        """Associate a custom field with a business location."""
        return self._put(
            "/v1/business/public/custom-fields/associate",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def create_custom_card(self, *, data: CreateCustomCardRequest) -> Any:
        """Create a custom profile card for a business."""
        return self._post(
            "/v1/business/public/card",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncCustomFieldsResource(AsyncResource):
    """Asynchronous custom fields operations."""

    async def create(self, *, data: CreateCustomFieldRequest) -> Any:
        """Create a new custom field."""
        return await self._post(
            "/v1/business/public/custom-fields/create",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update(self, *, field_id: str, data: UpdateCustomFieldRequest) -> Any:
        """Update an existing custom field by ID."""
        return await self._put(
            f"/v1/business/public/custom-fields/update/{field_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get(self, *, field_id: str, location_biz_number: str | None = None) -> CustomField:
        """Get a custom field by ID."""
        params: dict[str, Any] = {}
        if location_biz_number:
            params["locationBizNumber"] = location_biz_number
        return CustomField.model_validate(
            await self._get(f"/v1/business/public/custom-fields/get/{field_id}", params=params or None)
        )

    async def list(self, *, location_biz_number: str | None = None, data: CustomFieldListRequest | None = None) -> Any:
        """List custom fields with optional filtering and pagination."""
        params: dict[str, Any] = {}
        if location_biz_number:
            params["locationBizNumber"] = location_biz_number
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post(
            "/v1/business/public/custom-fields/getList",
            params=params or None,
            json=body,
        )

    async def delete(self, *, field_id: str) -> None:
        """Delete a custom field by ID."""
        await self._delete(f"/v1/business/public/custom-fields/delete/{field_id}")

    async def associate(self, *, data: AssociateCustomFieldRequest) -> Any:
        """Associate a custom field with a business location."""
        return await self._put(
            "/v1/business/public/custom-fields/associate",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def create_custom_card(self, *, data: CreateCustomCardRequest) -> Any:
        """Create a custom profile card for a business."""
        return await self._post(
            "/v1/business/public/card",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
