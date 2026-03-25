"""Conversation API resource (1 endpoint)."""

from __future__ import annotations

from typing import Any

from birdeye.models.conversation import ListConversationsRequest
from birdeye.resources._base import AsyncResource, SyncResource


class ConversationResource(SyncResource):
    """Synchronous conversation operations."""

    def list_conversations(self, *, data: ListConversationsRequest) -> Any:
        """List messenger conversations matching the given filters."""
        return self._post(
            "/v1/messenger/export",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncConversationResource(AsyncResource):
    """Asynchronous conversation operations."""

    async def list_conversations(self, *, data: ListConversationsRequest) -> Any:
        """List messenger conversations matching the given filters."""
        return await self._post(
            "/v1/messenger/export",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
