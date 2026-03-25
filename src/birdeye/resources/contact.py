"""Contact API resource (11 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.contact import (
    ChangePermissionRequest,
    CheckinRequest,
    Contact,
    ContactDetailsRequest,
    ContactListRequest,
    ContactUsRequest,
    DeleteContactRequest,
    GetContactRequest,
    OptOutFeedRequest,
    SaveContactRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class ContactResource(SyncResource):
    """Synchronous contact operations."""

    def save(self, *, business_id: str, data: SaveContactRequest) -> Contact:
        """Create or update a contact for a business."""
        return Contact.model_validate(
            self._post(
                "/v1/customer-v2/external/saveCustomer",
                params={"businessId": business_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def get(self, *, business_id: str, data: GetContactRequest) -> Contact:
        """Retrieve a contact by identifier for a business."""
        return Contact.model_validate(
            self._post(
                "/v1/customer-v2/external/getCustomer",
                params={"businessId": business_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def delete(self, *, business_id: str, data: DeleteContactRequest) -> None:
        """Delete a contact from a business."""
        self._post(
            "/v1/customer-v2/external/deleteCustomer",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def checkin(self, *, bid: str, data: CheckinRequest) -> Any:
        """Record a customer check-in for a business."""
        return self._post(
            "/v1/customer/checkin",
            params={"bid": bid},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_activity_log(
        self, *, customer_id: str, business_id: str | None = None, start_date: str | None = None, end_date: str | None = None
    ) -> Any:
        """Get the activity history for a customer."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        return self._get(f"/v1/customer/history/{customer_id}", params=params or None)

    def delete_by_id(self, *, customer_id: str) -> None:
        """Delete a customer by their unique ID."""
        self._delete(f"/v1/customer/id/{customer_id}")

    def change_permission(self, *, data: ChangePermissionRequest) -> Any:
        """Subscribe or unsubscribe a customer from communications."""
        return self._post(
            "/v1/customer-v2/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def list_contacts(
        self,
        *,
        business_id: str,
        page: int | None = None,
        size: int | None = None,
        order: str | None = None,
        sortby: str | None = None,
        data: ContactListRequest | None = None,
    ) -> Any:
        """List contacts for a business with optional pagination."""
        params: dict[str, Any] = {"businessId": business_id}
        if page is not None:
            params["page"] = page
        if size is not None:
            params["size"] = size
        if order:
            params["order"] = order
        if sortby:
            params["sortby"] = sortby
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post("/v2/customer/list", params=params, json=body or None)

    def get_details(
        self, *, tags: str | None = None, customfields: str | None = None, data: ContactDetailsRequest | None = None
    ) -> Any:
        """Get detailed customer or lead list with optional filters."""
        params: dict[str, Any] = {}
        if tags:
            params["tags"] = tags
        if customfields:
            params["customfields"] = customfields
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post("/v1/contact/details", params=params or None, json=body or None)

    def contact_us(self, *, business_id: str, data: ContactUsRequest) -> Any:
        """Submit a contact us request for a business."""
        return self._post(
            f"/v1/contactUs/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_opt_out_feed(self, *, business_id: str, data: OptOutFeedRequest) -> Any:
        """Get opt-out contact data for a business."""
        return self._post(
            f"/v1/contact/{business_id}/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncContactResource(AsyncResource):
    """Asynchronous contact operations."""

    async def save(self, *, business_id: str, data: SaveContactRequest) -> Contact:
        """Create or update a contact for a business."""
        return Contact.model_validate(
            await self._post(
                "/v1/customer-v2/external/saveCustomer",
                params={"businessId": business_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def get(self, *, business_id: str, data: GetContactRequest) -> Contact:
        """Retrieve a contact by identifier for a business."""
        return Contact.model_validate(
            await self._post(
                "/v1/customer-v2/external/getCustomer",
                params={"businessId": business_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def delete(self, *, business_id: str, data: DeleteContactRequest) -> None:
        """Delete a contact from a business."""
        await self._post(
            "/v1/customer-v2/external/deleteCustomer",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def checkin(self, *, bid: str, data: CheckinRequest) -> Any:
        """Record a customer check-in for a business."""
        return await self._post(
            "/v1/customer/checkin",
            params={"bid": bid},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_activity_log(
        self, *, customer_id: str, business_id: str | None = None, start_date: str | None = None, end_date: str | None = None
    ) -> Any:
        """Get the activity history for a customer."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        if start_date:
            params["startDate"] = start_date
        if end_date:
            params["endDate"] = end_date
        return await self._get(f"/v1/customer/history/{customer_id}", params=params or None)

    async def delete_by_id(self, *, customer_id: str) -> None:
        """Delete a customer by their unique ID."""
        await self._delete(f"/v1/customer/id/{customer_id}")

    async def change_permission(self, *, data: ChangePermissionRequest) -> Any:
        """Subscribe or unsubscribe a customer from communications."""
        return await self._post(
            "/v1/customer-v2/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def list_contacts(
        self,
        *,
        business_id: str,
        page: int | None = None,
        size: int | None = None,
        order: str | None = None,
        sortby: str | None = None,
        data: ContactListRequest | None = None,
    ) -> Any:
        """List contacts for a business with optional pagination."""
        params: dict[str, Any] = {"businessId": business_id}
        if page is not None:
            params["page"] = page
        if size is not None:
            params["size"] = size
        if order:
            params["order"] = order
        if sortby:
            params["sortby"] = sortby
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post("/v2/customer/list", params=params, json=body or None)

    async def get_details(
        self, *, tags: str | None = None, customfields: str | None = None, data: ContactDetailsRequest | None = None
    ) -> Any:
        """Get detailed customer or lead list with optional filters."""
        params: dict[str, Any] = {}
        if tags:
            params["tags"] = tags
        if customfields:
            params["customfields"] = customfields
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post("/v1/contact/details", params=params or None, json=body or None)

    async def contact_us(self, *, business_id: str, data: ContactUsRequest) -> Any:
        """Submit a contact us request for a business."""
        return await self._post(
            f"/v1/contactUs/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_opt_out_feed(self, *, business_id: str, data: OptOutFeedRequest) -> Any:
        """Get opt-out contact data for a business."""
        return await self._post(
            f"/v1/contact/{business_id}/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
