"""FAQ API resource (1 endpoint)."""

from __future__ import annotations

from typing import Any

from birdeye.models.faq import FAQGetAllRequest
from birdeye.resources._base import AsyncResource, SyncResource


class FAQResource(SyncResource):
    """Synchronous FAQ operations."""

    def get_all_qna(
        self,
        *,
        data: FAQGetAllRequest,
        s_index: int | None = None,
        count: int | None = None,
        order: str | None = None,
    ) -> Any:
        """Get all Q&A entries for the specified businesses."""
        params: dict[str, Any] = {}
        if s_index is not None:
            params["sIndex"] = s_index
        if count is not None:
            params["count"] = count
        if order is not None:
            params["order"] = order
        return self._post(
            "/v1/quero/external/get-all-qna",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncFAQResource(AsyncResource):
    """Asynchronous FAQ operations."""

    async def get_all_qna(
        self,
        *,
        data: FAQGetAllRequest,
        s_index: int | None = None,
        count: int | None = None,
        order: str | None = None,
    ) -> Any:
        """Get all Q&A entries for the specified businesses."""
        params: dict[str, Any] = {}
        if s_index is not None:
            params["sIndex"] = s_index
        if count is not None:
            params["count"] = count
        if order is not None:
            params["order"] = order
        return await self._post(
            "/v1/quero/external/get-all-qna",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
