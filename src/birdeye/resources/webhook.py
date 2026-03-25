"""Webhook API resource (2 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.webhook import CreateWebhookSubscriptionRequest
from birdeye.resources._base import AsyncResource, SyncResource


class WebhookResource(SyncResource):
    """Synchronous webhook operations."""

    def list_events(self) -> Any:
        return self._get("/v1/messenger/webhook/event")

    def create_subscription(self, *, data: CreateWebhookSubscriptionRequest) -> Any:
        return self._post(
            "/v1/messenger/subscribe/webhook/event",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncWebhookResource(AsyncResource):
    """Asynchronous webhook operations."""

    async def list_events(self) -> Any:
        return await self._get("/v1/messenger/webhook/event")

    async def create_subscription(self, *, data: CreateWebhookSubscriptionRequest) -> Any:
        return await self._post(
            "/v1/messenger/subscribe/webhook/event",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
