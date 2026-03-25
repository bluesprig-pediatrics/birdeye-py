"""Social API resource (6 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.social import (
    DeleteSocialPostRequest,
    EditPublishedPostRequest,
    EditScheduledPostRequest,
    ScheduleSocialPostRequest,
    SocialPerformanceReportRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class SocialResource(SyncResource):
    """Synchronous social operations."""

    def schedule_post(self, *, account_number: str, data: ScheduleSocialPostRequest) -> Any:
        return self._post(
            f"/v1/social/{account_number}/schedule",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def edit_scheduled_post(self, *, account_number: str, data: EditScheduledPostRequest) -> Any:
        return self._post(
            f"/v1/social/post/public/scheduled/edit/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def edit_published_post(self, *, account_number: str, data: EditPublishedPostRequest) -> Any:
        return self._post(
            f"/v1/social/post/public/published/edit/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_post(self, *, account_number: str, data: DeleteSocialPostRequest) -> Any:
        return self._post(
            f"/v1/social/post/public/delete/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def track_post(self, *, account_number: str, tracking_id: str) -> Any:
        return self._get(f"/v1/social/{account_number}/post/track/{tracking_id}")

    def get_performance_report(self, *, data: SocialPerformanceReportRequest) -> Any:
        return self._post(
            "/v1/social/open-url/performance/report",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncSocialResource(AsyncResource):
    """Asynchronous social operations."""

    async def schedule_post(self, *, account_number: str, data: ScheduleSocialPostRequest) -> Any:
        return await self._post(
            f"/v1/social/{account_number}/schedule",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def edit_scheduled_post(self, *, account_number: str, data: EditScheduledPostRequest) -> Any:
        return await self._post(
            f"/v1/social/post/public/scheduled/edit/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def edit_published_post(self, *, account_number: str, data: EditPublishedPostRequest) -> Any:
        return await self._post(
            f"/v1/social/post/public/published/edit/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_post(self, *, account_number: str, data: DeleteSocialPostRequest) -> Any:
        return await self._post(
            f"/v1/social/post/public/delete/{account_number}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def track_post(self, *, account_number: str, tracking_id: str) -> Any:
        return await self._get(f"/v1/social/{account_number}/post/track/{tracking_id}")

    async def get_performance_report(self, *, data: SocialPerformanceReportRequest) -> Any:
        return await self._post(
            "/v1/social/open-url/performance/report",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
