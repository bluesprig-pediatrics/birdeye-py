"""Report API resource (17 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.report import (
    ReportRequest,
    ResponseRateReportRequest,
    ReviewCountRatingByEmployeeRequest,
    ReviewCountRatingRequest,
    ReviewSiteReportRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class ReportResource(SyncResource):
    """Synchronous report operations."""

    def get_dashboard(self, *, bid: str) -> Any:
        """Get the SMB dashboard report for a business."""
        return self._get("/v1/reports/smb", params={"bid": bid})

    def get_email_analytics(
        self,
        *,
        business_id: str,
        from_date: str | None = None,
        to_date: str | None = None,
        days: int | None = None,
        months: int | None = None,
    ) -> Any:
        """Get email analytics for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if from_date:
            params["fromDate"] = from_date
        if to_date:
            params["toDate"] = to_date
        if days is not None:
            params["days"] = days
        if months is not None:
            params["months"] = months
        return self._get("/v1/reports/business/analytics/email", params=params)

    def get_reviews_over_time(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, data: ReportRequest | None = None
    ) -> Any:
        """Get reviews over time analytics for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post("/v1/reports/review/analytic/time", params=params, json=body or None)

    def get_ratings_by_location(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, data: ReportRequest | None = None
    ) -> Any:
        """Get ratings broken down by location for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._post("/v1/reports/rating/location", params=params, json=body or None)

    def get_review_count_by_rating(self, *, business_id: str, data: ReviewCountRatingRequest) -> Any:
        """Get review counts grouped by star rating for a business."""
        return self._post(
            f"/v1/review/report/count-by-rating/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_review_count_by_rating_employee(self, *, business_id: str, data: ReviewCountRatingByEmployeeRequest) -> Any:
        """Get review counts by rating broken down by employee."""
        return self._post(
            f"/v1/review/report/count-by-rating/employee/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_insights_by_location(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get review insights broken down by location."""
        return self._post(
            "/v1/keywords/opmetric/location",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_competitive_ranking(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get competitive ranking data for a business."""
        return self._post(
            "/v2/competitive/ranking",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_nps_over_time(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get NPS scores over time for a business."""
        return self._post(
            "/v1/reports/nps/time/elst",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_nps_by_location(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get NPS scores broken down by location."""
        return self._post(
            "/v1/reports/nps/location/elst",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_reviews_by_source(self, *, business_id: str, data: ReportRequest) -> Any:
        """Get review counts grouped by review source."""
        return self._post(
            "/v1/reports/count/reviewsite",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_visitor_report(self, *, business_id: str, data: ReportRequest) -> Any:
        """Get visitor count report for a business."""
        return self._post(
            "/v1/reports/count/visitors",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_usage_report(
        self,
        *,
        report_type: str | None = None,
        sindex: int | None = None,
        count: int | None = None,
        business_id: str | None = None,
    ) -> Any:
        """Get usage report data with optional type and pagination filters."""
        params: dict[str, Any] = {}
        if report_type:
            params["reportType"] = report_type
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if business_id:
            params["business_id"] = business_id
        return self._post("/v1/reports/usage", params=params or None)

    def get_response_rate_over_time(self, *, data: ResponseRateReportRequest) -> Any:
        """Get review response rate over time."""
        return self._post(
            "/v1/review/report/response-rate/time/rate-over-time",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_response_rate_by_location(
        self,
        *,
        data: ResponseRateReportRequest,
        order: str | None = None,
        sort_by: str | None = None,
        start_index: int | None = None,
        size: int | None = None,
    ) -> Any:
        """Get review response rate broken down by location."""
        params: dict[str, Any] = {}
        if order:
            params["order"] = order
        if sort_by:
            params["sortBy"] = sort_by
        if start_index is not None:
            params["startIndex"] = start_index
        if size is not None:
            params["size"] = size
        return self._post(
            "/v1/review/report/response-rate/by-location/overview",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_avg_response_time_by_location(
        self,
        *,
        data: ResponseRateReportRequest,
        order: str | None = None,
        sort_by: str | None = None,
        start_index: int | None = None,
        size: int | None = None,
    ) -> Any:
        """Get average review response time broken down by location."""
        params: dict[str, Any] = {}
        if order:
            params["order"] = order
        if sort_by:
            params["sortBy"] = sort_by
        if start_index is not None:
            params["startIndex"] = start_index
        if size is not None:
            params["size"] = size
        return self._post(
            "/v1/review/report/avg-response-time/by-location",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_avg_response_time_over_time(self, *, data: ResponseRateReportRequest) -> Any:
        """Get average review response time over time."""
        return self._post(
            "/v1/review/report/avg-response-time/time",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncReportResource(AsyncResource):
    """Asynchronous report operations."""

    async def get_dashboard(self, *, bid: str) -> Any:
        """Get the SMB dashboard report for a business."""
        return await self._get("/v1/reports/smb", params={"bid": bid})

    async def get_email_analytics(
        self,
        *,
        business_id: str,
        from_date: str | None = None,
        to_date: str | None = None,
        days: int | None = None,
        months: int | None = None,
    ) -> Any:
        """Get email analytics for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if from_date:
            params["fromDate"] = from_date
        if to_date:
            params["toDate"] = to_date
        if days is not None:
            params["days"] = days
        if months is not None:
            params["months"] = months
        return await self._get("/v1/reports/business/analytics/email", params=params)

    async def get_reviews_over_time(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, data: ReportRequest | None = None
    ) -> Any:
        """Get reviews over time analytics for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post("/v1/reports/review/analytic/time", params=params, json=body or None)

    async def get_ratings_by_location(
        self, *, business_id: str, sortby: str | None = None, sorder: str | None = None, data: ReportRequest | None = None
    ) -> Any:
        """Get ratings broken down by location for a business."""
        params: dict[str, Any] = {"businessId": business_id}
        if sortby:
            params["sortby"] = sortby
        if sorder:
            params["sorder"] = sorder
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._post("/v1/reports/rating/location", params=params, json=body or None)

    async def get_review_count_by_rating(self, *, business_id: str, data: ReviewCountRatingRequest) -> Any:
        """Get review counts grouped by star rating for a business."""
        return await self._post(
            f"/v1/review/report/count-by-rating/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_review_count_by_rating_employee(self, *, business_id: str, data: ReviewCountRatingByEmployeeRequest) -> Any:
        """Get review counts by rating broken down by employee."""
        return await self._post(
            f"/v1/review/report/count-by-rating/employee/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_insights_by_location(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get review insights broken down by location."""
        return await self._post(
            "/v1/keywords/opmetric/location",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_competitive_ranking(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get competitive ranking data for a business."""
        return await self._post(
            "/v2/competitive/ranking",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_nps_over_time(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get NPS scores over time for a business."""
        return await self._post(
            "/v1/reports/nps/time/elst",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_nps_by_location(self, *, business_id: str, data: ReviewSiteReportRequest) -> Any:
        """Get NPS scores broken down by location."""
        return await self._post(
            "/v1/reports/nps/location/elst",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_reviews_by_source(self, *, business_id: str, data: ReportRequest) -> Any:
        """Get review counts grouped by review source."""
        return await self._post(
            "/v1/reports/count/reviewsite",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_visitor_report(self, *, business_id: str, data: ReportRequest) -> Any:
        """Get visitor count report for a business."""
        return await self._post(
            "/v1/reports/count/visitors",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_usage_report(
        self,
        *,
        report_type: str | None = None,
        sindex: int | None = None,
        count: int | None = None,
        business_id: str | None = None,
    ) -> Any:
        """Get usage report data with optional type and pagination filters."""
        params: dict[str, Any] = {}
        if report_type:
            params["reportType"] = report_type
        if sindex is not None:
            params["sindex"] = sindex
        if count is not None:
            params["count"] = count
        if business_id:
            params["business_id"] = business_id
        return await self._post("/v1/reports/usage", params=params or None)

    async def get_response_rate_over_time(self, *, data: ResponseRateReportRequest) -> Any:
        """Get review response rate over time."""
        return await self._post(
            "/v1/review/report/response-rate/time/rate-over-time",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_response_rate_by_location(
        self,
        *,
        data: ResponseRateReportRequest,
        order: str | None = None,
        sort_by: str | None = None,
        start_index: int | None = None,
        size: int | None = None,
    ) -> Any:
        """Get review response rate broken down by location."""
        params: dict[str, Any] = {}
        if order:
            params["order"] = order
        if sort_by:
            params["sortBy"] = sort_by
        if start_index is not None:
            params["startIndex"] = start_index
        if size is not None:
            params["size"] = size
        return await self._post(
            "/v1/review/report/response-rate/by-location/overview",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_avg_response_time_by_location(
        self,
        *,
        data: ResponseRateReportRequest,
        order: str | None = None,
        sort_by: str | None = None,
        start_index: int | None = None,
        size: int | None = None,
    ) -> Any:
        """Get average review response time broken down by location."""
        params: dict[str, Any] = {}
        if order:
            params["order"] = order
        if sort_by:
            params["sortBy"] = sort_by
        if start_index is not None:
            params["startIndex"] = start_index
        if size is not None:
            params["size"] = size
        return await self._post(
            "/v1/review/report/avg-response-time/by-location",
            params=params or None,
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_avg_response_time_over_time(self, *, data: ResponseRateReportRequest) -> Any:
        """Get average review response time over time."""
        return await self._post(
            "/v1/review/report/avg-response-time/time",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
