"""Survey API resource (6 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.survey import (
    CreateSurveyRequest,
    Survey,
    SurveyListResponsesRequest,
    UpdateSurveySettingsRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class SurveyResource(SyncResource):
    """Synchronous survey operations."""

    def get(self, *, survey_id: str, business_id: str | None = None, lang: str | None = None) -> Survey:
        """Get a survey by ID."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        if lang:
            params["lang"] = lang
        return Survey.model_validate(self._get(f"/v1/survey/{survey_id}", params=params or None))

    def submit(self, *, survey_id: str, business_id: str | None = None, data: dict[str, Any] | None = None) -> Any:
        """Submit a response to a survey."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        return self._post(f"/v1/survey/{survey_id}/submit", params=params or None, json=data)

    def list_responses(
        self,
        *,
        survey_id: str,
        business_number: str | None = None,
        page: int | None = None,
        size: int | None = None,
        sortby: str | None = None,
        sorder: str | None = None,
        include_ticket_id: bool | None = None,
        data: SurveyListResponsesRequest | None = None,
    ) -> Any:
        """List responses for a survey."""
        params: dict[str, Any] = {}
        if business_number:
            params["businessNumber"] = business_number
        if page is not None:
            params["page"] = page
        if size is not None:
            params["size"] = size
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        if include_ticket_id is not None:
            params["includeTicketId"] = include_ticket_id
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post(f"/v1/survey/ext/list/responses/{survey_id}", params=params or None, json=body or None)

    def get_all(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, search_str: str | None = None
    ) -> Any:
        """Get all surveys for a business."""
        params: dict[str, Any] = {}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        if search_str:
            params["searchStr"] = search_str
        return self._get(f"/v1/survey/business/{business_id}/all", params=params or None)

    def create(self, *, business_id: str, data: CreateSurveyRequest) -> Any:
        """Create a new survey for a business."""
        return self._post(
            f"/v1/survey/external/create/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_settings(
        self, *, survey_id: str, business_id: str | None = None, data: UpdateSurveySettingsRequest | None = None
    ) -> Any:
        """Update settings for a survey."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post(f"/v1/survey/{survey_id}/settings/update", params=params or None, json=body or None)


class AsyncSurveyResource(AsyncResource):
    """Asynchronous survey operations."""

    async def get(self, *, survey_id: str, business_id: str | None = None, lang: str | None = None) -> Survey:
        """Get a survey by ID."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        if lang:
            params["lang"] = lang
        return Survey.model_validate(await self._get(f"/v1/survey/{survey_id}", params=params or None))

    async def submit(self, *, survey_id: str, business_id: str | None = None, data: dict[str, Any] | None = None) -> Any:
        """Submit a response to a survey."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        return await self._post(f"/v1/survey/{survey_id}/submit", params=params or None, json=data)

    async def list_responses(
        self,
        *,
        survey_id: str,
        business_number: str | None = None,
        page: int | None = None,
        size: int | None = None,
        sortby: str | None = None,
        sorder: str | None = None,
        include_ticket_id: bool | None = None,
        data: SurveyListResponsesRequest | None = None,
    ) -> Any:
        """List responses for a survey."""
        params: dict[str, Any] = {}
        if business_number:
            params["businessNumber"] = business_number
        if page is not None:
            params["page"] = page
        if size is not None:
            params["size"] = size
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        if include_ticket_id is not None:
            params["includeTicketId"] = include_ticket_id
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post(f"/v1/survey/ext/list/responses/{survey_id}", params=params or None, json=body or None)

    async def get_all(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, search_str: str | None = None
    ) -> Any:
        """Get all surveys for a business."""
        params: dict[str, Any] = {}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        if search_str:
            params["searchStr"] = search_str
        return await self._get(f"/v1/survey/business/{business_id}/all", params=params or None)

    async def create(self, *, business_id: str, data: CreateSurveyRequest) -> Any:
        """Create a new survey for a business."""
        return await self._post(
            f"/v1/survey/external/create/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_settings(
        self, *, survey_id: str, business_id: str | None = None, data: UpdateSurveySettingsRequest | None = None
    ) -> Any:
        """Update settings for a survey."""
        params: dict[str, Any] = {}
        if business_id:
            params["businessId"] = business_id
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post(f"/v1/survey/{survey_id}/settings/update", params=params or None, json=body or None)
