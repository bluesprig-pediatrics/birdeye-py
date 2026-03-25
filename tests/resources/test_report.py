import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.report import (
    ReportRequest,
    ResponseRateReportRequest,
    ReviewCountRatingByEmployeeRequest,
    ReviewCountRatingRequest,
    ReviewSiteReportRequest,
)
from birdeye.resources.report import AsyncReportResource, ReportResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestReportResourceSync:
    @respx.mock
    def test_get_dashboard(self):
        respx.get(f"{BASE_URL}/v1/reports/smb").respond(200, json={"data": {}})
        resource = ReportResource(_sync_transport())
        result = resource.get_dashboard(bid="123")
        assert result is not None

    @respx.mock
    def test_get_nps_over_time(self):
        respx.post(f"{BASE_URL}/v1/reports/nps/time/elst").respond(200, json={"nps": [{"date": "01/2020", "score": 45}]})
        resource = ReportResource(_sync_transport())
        req = ReviewSiteReportRequest(start_date="10/08/2019", end_date="01/15/2020")
        result = resource.get_nps_over_time(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_response_rate_over_time(self):
        respx.post(f"{BASE_URL}/v1/review/report/response-rate/time/rate-over-time").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ResponseRateReportRequest(
            business_numbers=[172957184851864],
            start_date="02/25/2025",
            end_date="02/01/2026",
        )
        result = resource.get_response_rate_over_time(data=req)
        assert result is not None

    @respx.mock
    def test_get_usage_report(self):
        respx.post(f"{BASE_URL}/v1/reports/usage").respond(200, json={"usage": []})
        resource = ReportResource(_sync_transport())
        result = resource.get_usage_report(report_type="sms", business_id="123")
        assert result is not None

    @respx.mock
    def test_get_usage_report_with_pagination(self):
        respx.post(f"{BASE_URL}/v1/reports/usage").respond(200, json={"usage": []})
        resource = ReportResource(_sync_transport())
        result = resource.get_usage_report(report_type="email", sindex=0, count=25, business_id="123")
        assert result is not None


    @respx.mock
    def test_get_email_analytics(self):
        respx.get(f"{BASE_URL}/v1/reports/business/analytics/email").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        result = resource.get_email_analytics(business_id="123", from_date="01/01/2024", to_date="12/31/2024", days=30, months=3)
        assert result is not None

    @respx.mock
    def test_get_reviews_over_time(self):
        respx.post(f"{BASE_URL}/v1/reports/review/analytic/time").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_reviews_over_time(business_id="123", sortby="date", sorder="asc", data=req)
        assert result is not None

    @respx.mock
    def test_get_reviews_over_time_no_data(self):
        respx.post(f"{BASE_URL}/v1/reports/review/analytic/time").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        result = resource.get_reviews_over_time(business_id="123")
        assert result is not None

    @respx.mock
    def test_get_ratings_by_location(self):
        respx.post(f"{BASE_URL}/v1/reports/rating/location").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_ratings_by_location(business_id="123", sortby="rating", sorder="desc", data=req)
        assert result is not None

    @respx.mock
    def test_get_ratings_by_location_no_data(self):
        respx.post(f"{BASE_URL}/v1/reports/rating/location").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        result = resource.get_ratings_by_location(business_id="123")
        assert result is not None

    @respx.mock
    def test_get_review_count_by_rating(self):
        respx.post(f"{BASE_URL}/v1/review/report/count-by-rating/123").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReviewCountRatingRequest(business_numbers=[123], from_date="01/01/2024", to_date="12/31/2024")
        result = resource.get_review_count_by_rating(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_review_count_by_rating_employee(self):
        respx.post(f"{BASE_URL}/v1/review/report/count-by-rating/employee/123").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReviewCountRatingByEmployeeRequest(business_numbers=[123])
        result = resource.get_review_count_by_rating_employee(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_insights_by_location(self):
        respx.post(f"{BASE_URL}/v1/keywords/opmetric/location").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_insights_by_location(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_competitive_ranking(self):
        respx.post(f"{BASE_URL}/v2/competitive/ranking").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_competitive_ranking(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_nps_by_location(self):
        respx.post(f"{BASE_URL}/v1/reports/nps/location/elst").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_nps_by_location(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_reviews_by_source(self):
        respx.post(f"{BASE_URL}/v1/reports/count/reviewsite").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_reviews_by_source(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_visitor_report(self):
        respx.post(f"{BASE_URL}/v1/reports/count/visitors").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_visitor_report(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_response_rate_by_location(self):
        respx.post(f"{BASE_URL}/v1/review/report/response-rate/by-location/overview").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_response_rate_by_location(data=req, order="asc", sort_by="location", start_index=0, size=10)
        assert result is not None

    @respx.mock
    def test_get_avg_response_time_by_location(self):
        respx.post(f"{BASE_URL}/v1/review/report/avg-response-time/by-location").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_avg_response_time_by_location(data=req, order="desc", sort_by="time", start_index=0, size=5)
        assert result is not None

    @respx.mock
    def test_get_avg_response_time_over_time(self):
        respx.post(f"{BASE_URL}/v1/review/report/avg-response-time/time").respond(200, json={"data": []})
        resource = ReportResource(_sync_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_avg_response_time_over_time(data=req)
        assert result is not None


class TestReportResourceAsync:
    @respx.mock
    async def test_get_dashboard(self):
        respx.get(f"{BASE_URL}/v1/reports/smb").respond(200, json={"data": {}})
        resource = AsyncReportResource(_async_transport())
        result = await resource.get_dashboard(bid="456")
        assert result is not None

    @respx.mock
    async def test_get_email_analytics(self):
        respx.get(f"{BASE_URL}/v1/reports/business/analytics/email").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        result = await resource.get_email_analytics(
            business_id="123",
            from_date="01/01/2024",
            to_date="12/31/2024",
            days=30,
            months=3,
        )
        assert result is not None

    @respx.mock
    async def test_get_reviews_over_time(self):
        respx.post(f"{BASE_URL}/v1/reports/review/analytic/time").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_reviews_over_time(business_id="123", sortby="date", sorder="asc", data=req)
        assert result is not None

    @respx.mock
    async def test_get_ratings_by_location(self):
        respx.post(f"{BASE_URL}/v1/reports/rating/location").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        result = await resource.get_ratings_by_location(business_id="123", sortby="rating", sorder="desc")
        assert result is not None

    @respx.mock
    async def test_get_review_count_by_rating(self):
        respx.post(f"{BASE_URL}/v1/review/report/count-by-rating/123").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewCountRatingRequest(business_numbers=[123])
        result = await resource.get_review_count_by_rating(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_review_count_by_rating_employee(self):
        respx.post(f"{BASE_URL}/v1/review/report/count-by-rating/employee/123").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewCountRatingByEmployeeRequest(business_numbers=[123])
        result = await resource.get_review_count_by_rating_employee(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_insights_by_location(self):
        respx.post(f"{BASE_URL}/v1/keywords/opmetric/location").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_insights_by_location(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_competitive_ranking(self):
        respx.post(f"{BASE_URL}/v2/competitive/ranking").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_competitive_ranking(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_nps_over_time(self):
        respx.post(f"{BASE_URL}/v1/reports/nps/time/elst").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_nps_over_time(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_nps_by_location(self):
        respx.post(f"{BASE_URL}/v1/reports/nps/location/elst").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReviewSiteReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_nps_by_location(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_reviews_by_source(self):
        respx.post(f"{BASE_URL}/v1/reports/count/reviewsite").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_reviews_by_source(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_visitor_report(self):
        respx.post(f"{BASE_URL}/v1/reports/count/visitors").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_visitor_report(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_usage_report(self):
        respx.post(f"{BASE_URL}/v1/reports/usage").respond(200, json={"usage": []})
        resource = AsyncReportResource(_async_transport())
        result = await resource.get_usage_report(report_type="sms", sindex=0, count=10, business_id="123")
        assert result is not None

    @respx.mock
    async def test_get_response_rate_over_time(self):
        respx.post(f"{BASE_URL}/v1/review/report/response-rate/time/rate-over-time").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_response_rate_over_time(data=req)
        assert result is not None

    @respx.mock
    async def test_get_response_rate_by_location(self):
        respx.post(f"{BASE_URL}/v1/review/report/response-rate/by-location/overview").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_response_rate_by_location(data=req, order="asc", sort_by="loc", start_index=0, size=5)
        assert result is not None

    @respx.mock
    async def test_get_avg_response_time_by_location(self):
        respx.post(f"{BASE_URL}/v1/review/report/avg-response-time/by-location").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_avg_response_time_by_location(data=req, order="desc", sort_by="time", start_index=0, size=5)
        assert result is not None

    @respx.mock
    async def test_get_avg_response_time_over_time(self):
        respx.post(f"{BASE_URL}/v1/review/report/avg-response-time/time").respond(200, json={"data": []})
        resource = AsyncReportResource(_async_transport())
        req = ResponseRateReportRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_avg_response_time_over_time(data=req)
        assert result is not None
