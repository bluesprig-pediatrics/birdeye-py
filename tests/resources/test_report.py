import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.report import ReportRequest, ResponseRateReportRequest, ReviewSiteReportRequest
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
        respx.post(f"{BASE_URL}/v1/reports/nps/time/elst").respond(
            200, json={"nps": [{"date": "01/2020", "score": 45}]}
        )
        resource = ReportResource(_sync_transport())
        req = ReviewSiteReportRequest(start_date="10/08/2019", end_date="01/15/2020")
        result = resource.get_nps_over_time(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_response_rate_over_time(self):
        respx.post(f"{BASE_URL}/v1/review/report/response-rate/time/rate-over-time").respond(
            200, json={"data": []}
        )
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


class TestReportResourceAsync:
    @respx.mock
    async def test_get_dashboard(self):
        respx.get(f"{BASE_URL}/v1/reports/smb").respond(200, json={"data": {}})
        resource = AsyncReportResource(_async_transport())
        result = await resource.get_dashboard(bid="456")
        assert result is not None
