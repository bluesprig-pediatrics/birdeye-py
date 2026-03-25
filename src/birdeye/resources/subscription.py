"""Subscription API resource (2 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.subscription import CreateSubscriptionRequest
from birdeye.resources._base import AsyncResource, SyncResource


class SubscriptionResource(SyncResource):
    """Synchronous subscription operations."""

    def subscribe(self, *, business_id: str, data: CreateSubscriptionRequest) -> Any:
        """Subscribe to event notifications for a business."""
        return self._post(
            "/v1/subscriptions/subscribe",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def unsubscribe(self, *, subscription_id: str, business_id: str) -> Any:
        """Unsubscribe from event notifications for a business."""
        return self._get(
            f"/v1/subscriptions/unsubscribe/{subscription_id}",
            params={"businessId": business_id},
        )


class AsyncSubscriptionResource(AsyncResource):
    """Asynchronous subscription operations."""

    async def subscribe(self, *, business_id: str, data: CreateSubscriptionRequest) -> Any:
        """Subscribe to event notifications for a business."""
        return await self._post(
            "/v1/subscriptions/subscribe",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def unsubscribe(self, *, subscription_id: str, business_id: str) -> Any:
        """Unsubscribe from event notifications for a business."""
        return await self._get(
            f"/v1/subscriptions/unsubscribe/{subscription_id}",
            params={"businessId": business_id},
        )
