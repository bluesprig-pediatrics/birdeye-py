"""Ticketing API resource (4 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.ticketing import (
    AddTicketCommentRequest,
    CreateTicketRequest,
    GetAllTicketsRequest,
    UpdateTicketRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class TicketingResource(SyncResource):
    """Synchronous ticketing operations."""

    def create_ticket(self, *, business_number: str, data: CreateTicketRequest) -> Any:
        """Create a new support ticket for a business."""
        return self._put(
            f"/v1/ticket/{business_number}/create-ticket",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def add_comment(self, *, business_number: str, data: AddTicketCommentRequest) -> Any:
        """Add a comment to a support ticket."""
        return self._post(
            f"/v1/ticket/{business_number}/comment-activity",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_ticket(self, *, business_number: str, data: UpdateTicketRequest) -> Any:
        """Update the status or assignee of a support ticket."""
        return self._put(
            f"/v1/ticket/{business_number}/update",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_all(
        self,
        *,
        business_number: str,
        data: GetAllTicketsRequest,
        op: str | None = None,
        sort_order: str | None = None,
        count: int | None = None,
        s_index: int | None = None,
        sort_by: str | None = None,
        total_count: bool | None = None,
    ) -> Any:
        """Get all support tickets for a business."""
        params: dict[str, Any] = {}
        if op is not None:
            params["op"] = op
        if sort_order is not None:
            params["sortOrder"] = sort_order
        if count is not None:
            params["count"] = count
        if s_index is not None:
            params["sIndex"] = s_index
        if sort_by is not None:
            params["sortBy"] = sort_by
        if total_count is not None:
            params["totalCount"] = total_count
        return self._post(
            f"/v1/ticket/{business_number}/get/all",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncTicketingResource(AsyncResource):
    """Asynchronous ticketing operations."""

    async def create_ticket(self, *, business_number: str, data: CreateTicketRequest) -> Any:
        """Create a new support ticket for a business."""
        return await self._put(
            f"/v1/ticket/{business_number}/create-ticket",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def add_comment(self, *, business_number: str, data: AddTicketCommentRequest) -> Any:
        """Add a comment to a support ticket."""
        return await self._post(
            f"/v1/ticket/{business_number}/comment-activity",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_ticket(self, *, business_number: str, data: UpdateTicketRequest) -> Any:
        """Update the status or assignee of a support ticket."""
        return await self._put(
            f"/v1/ticket/{business_number}/update",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_all(
        self,
        *,
        business_number: str,
        data: GetAllTicketsRequest,
        op: str | None = None,
        sort_order: str | None = None,
        count: int | None = None,
        s_index: int | None = None,
        sort_by: str | None = None,
        total_count: bool | None = None,
    ) -> Any:
        """Get all support tickets for a business."""
        params: dict[str, Any] = {}
        if op is not None:
            params["op"] = op
        if sort_order is not None:
            params["sortOrder"] = sort_order
        if count is not None:
            params["count"] = count
        if s_index is not None:
            params["sIndex"] = s_index
        if sort_by is not None:
            params["sortBy"] = sort_by
        if total_count is not None:
            params["totalCount"] = total_count
        return await self._post(
            f"/v1/ticket/{business_number}/get/all",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
