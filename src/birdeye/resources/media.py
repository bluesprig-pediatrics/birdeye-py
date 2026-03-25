"""Business Media API resource (4 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.media import (
    DeleteMediaRequest,
    UpdateMediaRequest,
    UploadMediaRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class MediaResource(SyncResource):
    """Synchronous media operations."""

    def upload(self, *, business_number: str, data: UploadMediaRequest) -> Any:
        return self._post(
            f"/v1/business/{business_number}/upload/media",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get(self, *, business_number: str) -> Any:
        return self._get(f"/v1/business/{business_number}/media/get")

    def update(self, *, business_number: str, media_id: str, data: UpdateMediaRequest) -> Any:
        return self._put(
            f"/v1/business/{business_number}/update/media/{media_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete(self, *, business_number: str, data: DeleteMediaRequest) -> None:
        self._delete(
            f"/v1/business/{business_number}/media/delete",
        )


class AsyncMediaResource(AsyncResource):
    """Asynchronous media operations."""

    async def upload(self, *, business_number: str, data: UploadMediaRequest) -> Any:
        return await self._post(
            f"/v1/business/{business_number}/upload/media",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get(self, *, business_number: str) -> Any:
        return await self._get(f"/v1/business/{business_number}/media/get")

    async def update(self, *, business_number: str, media_id: str, data: UpdateMediaRequest) -> Any:
        return await self._put(
            f"/v1/business/{business_number}/update/media/{media_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete(self, *, business_number: str, data: DeleteMediaRequest) -> None:
        await self._delete(
            f"/v1/business/{business_number}/media/delete",
        )
