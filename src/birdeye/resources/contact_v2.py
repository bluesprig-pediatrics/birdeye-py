"""Contact V2 API resource (5 endpoints).

Every Contact V2 endpoint requires the ``x-business-number`` header in
addition to the API key, so each method takes a ``business_number``.
"""

from __future__ import annotations

from typing import Any

from birdeye.models.contact import (
    ChangePermissionRequest,
    CheckinV2Request,
    Contact,
    GetContactRequest,
    OptOutFeedRequest,
    UpsertContactV2Request,
)
from birdeye.resources._base import AsyncResource, SyncResource


def _headers(business_number: str) -> dict[str, str]:
    return {"x-business-number": business_number}


class ContactV2Resource(SyncResource):
    """Synchronous contact v2 operations (with email/SMS preferences)."""

    def upsert(self, *, business_number: str, data: UpsertContactV2Request) -> Contact:
        """Create or update a contact with email/SMS preferences."""
        return Contact.model_validate(
            self._post(
                "/v1/contact/external/preferences/saveCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
                headers=_headers(business_number),
            )
        )

    def retrieve(self, *, business_number: str, data: GetContactRequest) -> Contact:
        """Retrieve a contact with preference data."""
        return Contact.model_validate(
            self._post(
                "/v1/contact/external/preferences/getCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
                headers=_headers(business_number),
            )
        )

    def checkin(self, *, business_number: str, data: CheckinV2Request) -> Any:
        """Record a customer check-in with preference support."""
        return self._post(
            "/v1/contact/external/preferences/checkin",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )

    def update_preferences(self, *, business_number: str, data: ChangePermissionRequest) -> Any:
        """Update communication preferences for a contact."""
        return self._post(
            "/v1/contact/external/preferences/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )

    def get_opted_out(self, *, business_number: str, data: OptOutFeedRequest) -> Any:
        """Get opted-out contact data with preference details."""
        return self._post(
            "/v1/contact/external/preferences/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )


class AsyncContactV2Resource(AsyncResource):
    """Asynchronous contact v2 operations (with email/SMS preferences)."""

    async def upsert(self, *, business_number: str, data: UpsertContactV2Request) -> Contact:
        """Create or update a contact with email/SMS preferences."""
        return Contact.model_validate(
            await self._post(
                "/v1/contact/external/preferences/saveCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
                headers=_headers(business_number),
            )
        )

    async def retrieve(self, *, business_number: str, data: GetContactRequest) -> Contact:
        """Retrieve a contact with preference data."""
        return Contact.model_validate(
            await self._post(
                "/v1/contact/external/preferences/getCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
                headers=_headers(business_number),
            )
        )

    async def checkin(self, *, business_number: str, data: CheckinV2Request) -> Any:
        """Record a customer check-in with preference support."""
        return await self._post(
            "/v1/contact/external/preferences/checkin",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )

    async def update_preferences(self, *, business_number: str, data: ChangePermissionRequest) -> Any:
        """Update communication preferences for a contact."""
        return await self._post(
            "/v1/contact/external/preferences/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )

    async def get_opted_out(self, *, business_number: str, data: OptOutFeedRequest) -> Any:
        """Get opted-out contact data with preference details."""
        return await self._post(
            "/v1/contact/external/preferences/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
            headers=_headers(business_number),
        )
