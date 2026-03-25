"""Contact V2 API resource (5 endpoints)."""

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


class ContactV2Resource(SyncResource):
    """Synchronous contact v2 operations (with email/SMS preferences)."""

    def upsert(self, *, data: UpsertContactV2Request) -> Contact:
        """Create or update a contact with email/SMS preferences."""
        return Contact.model_validate(
            self._post(
                "/v1/contact/external/preferences/saveCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def retrieve(self, *, data: GetContactRequest) -> Contact:
        """Retrieve a contact with preference data."""
        return Contact.model_validate(
            self._post(
                "/v1/contact/external/preferences/getCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def checkin(self, *, data: CheckinV2Request) -> Any:
        """Record a customer check-in with preference support."""
        return self._post(
            "/v1/contact/external/preferences/checkin",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_preferences(self, *, data: ChangePermissionRequest) -> Any:
        """Update communication preferences for a contact."""
        return self._post(
            "/v1/contact/external/preferences/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_opted_out(self, *, data: OptOutFeedRequest) -> Any:
        """Get opted-out contact data with preference details."""
        return self._post(
            "/v1/contact/external/preferences/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncContactV2Resource(AsyncResource):
    """Asynchronous contact v2 operations (with email/SMS preferences)."""

    async def upsert(self, *, data: UpsertContactV2Request) -> Contact:
        """Create or update a contact with email/SMS preferences."""
        return Contact.model_validate(
            await self._post(
                "/v1/contact/external/preferences/saveCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def retrieve(self, *, data: GetContactRequest) -> Contact:
        """Retrieve a contact with preference data."""
        return Contact.model_validate(
            await self._post(
                "/v1/contact/external/preferences/getCustomer",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def checkin(self, *, data: CheckinV2Request) -> Any:
        """Record a customer check-in with preference support."""
        return await self._post(
            "/v1/contact/external/preferences/checkin",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_preferences(self, *, data: ChangePermissionRequest) -> Any:
        """Update communication preferences for a contact."""
        return await self._post(
            "/v1/contact/external/preferences/change-permission",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_opted_out(self, *, data: OptOutFeedRequest) -> Any:
        """Get opted-out contact data with preference details."""
        return await self._post(
            "/v1/contact/external/preferences/update-feed",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
