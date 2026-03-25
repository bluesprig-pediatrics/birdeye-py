import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.social import (
    DeleteSocialPostRequest,
    EditPublishedPostRequest,
    EditScheduledPostRequest,
    ScheduleSocialPostRequest,
    SocialPerformanceReportRequest,
)
from birdeye.resources.social import AsyncSocialResource, SocialResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestSocialResourceSync:
    @respx.mock
    def test_schedule_post(self):
        respx.post(f"{BASE_URL}/v1/social/123/schedule").respond(200, json={"trackingId": "t123", "status": "scheduled"})
        resource = SocialResource(_sync_transport())
        req = ScheduleSocialPostRequest(text="Hello world", social_site="GOOGLEMYBUSINESS")
        result = resource.schedule_post(account_number="123", data=req)
        assert result is not None

    @respx.mock
    def test_track_post(self):
        respx.get(f"{BASE_URL}/v1/social/123/post/track/t123").respond(200, json={"trackingId": "t123", "status": "published"})
        resource = SocialResource(_sync_transport())
        result = resource.track_post(account_number="123", tracking_id="t123")
        assert result is not None

    @respx.mock
    def test_delete_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/delete/123").respond(200, json={"success": True})
        resource = SocialResource(_sync_transport())
        req = DeleteSocialPostRequest(tracking_id="t123", sub_business_numbers=[123456780])
        result = resource.delete_post(account_number="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_performance_report(self):
        respx.post(f"{BASE_URL}/v1/social/open-url/performance/report").respond(200, json={"data": []})
        resource = SocialResource(_sync_transport())
        req = SocialPerformanceReportRequest(start_date="02/03/2021", end_date="02/10/2026")
        result = resource.get_performance_report(data=req)
        assert result is not None


    @respx.mock
    def test_edit_scheduled_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/scheduled/edit/123").respond(200, json={"status": "updated"})
        resource = SocialResource(_sync_transport())
        req = EditScheduledPostRequest(tracking_id="t123", text="Updated text")
        result = resource.edit_scheduled_post(account_number="123", data=req)
        assert result is not None

    @respx.mock
    def test_edit_published_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/published/edit/123").respond(200, json={"status": "updated"})
        resource = SocialResource(_sync_transport())
        req = EditPublishedPostRequest(tracking_id="t123", text="Edited text")
        result = resource.edit_published_post(account_number="123", data=req)
        assert result is not None


class TestSocialResourceAsync:
    @respx.mock
    async def test_schedule_post(self):
        respx.post(f"{BASE_URL}/v1/social/456/schedule").respond(200, json={"trackingId": "t456"})
        resource = AsyncSocialResource(_async_transport())
        req = ScheduleSocialPostRequest(text="Async post", social_site="FACEBOOK")
        result = await resource.schedule_post(account_number="456", data=req)
        assert result is not None

    @respx.mock
    async def test_edit_scheduled_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/scheduled/edit/456").respond(200, json={})
        resource = AsyncSocialResource(_async_transport())
        req = EditScheduledPostRequest(tracking_id="t456", text="Async edited")
        result = await resource.edit_scheduled_post(account_number="456", data=req)
        assert result is not None

    @respx.mock
    async def test_edit_published_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/published/edit/456").respond(200, json={})
        resource = AsyncSocialResource(_async_transport())
        req = EditPublishedPostRequest(tracking_id="t456", text="Async published edited")
        result = await resource.edit_published_post(account_number="456", data=req)
        assert result is not None

    @respx.mock
    async def test_delete_post(self):
        respx.post(f"{BASE_URL}/v1/social/post/public/delete/456").respond(200, json={})
        resource = AsyncSocialResource(_async_transport())
        req = DeleteSocialPostRequest(tracking_id="t456")
        result = await resource.delete_post(account_number="456", data=req)
        assert result is not None

    @respx.mock
    async def test_track_post(self):
        respx.get(f"{BASE_URL}/v1/social/456/post/track/t456").respond(200, json={"status": "published"})
        resource = AsyncSocialResource(_async_transport())
        result = await resource.track_post(account_number="456", tracking_id="t456")
        assert result is not None

    @respx.mock
    async def test_get_performance_report(self):
        respx.post(f"{BASE_URL}/v1/social/open-url/performance/report").respond(200, json={"data": []})
        resource = AsyncSocialResource(_async_transport())
        req = SocialPerformanceReportRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_performance_report(data=req)
        assert result is not None
