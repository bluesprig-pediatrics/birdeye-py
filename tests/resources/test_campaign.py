import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.campaign import (
    CampaignRequestUrlRequest,
    DefaultReviewSourcesRequest,
)
from birdeye.resources.campaign import AsyncCampaignResource, CampaignResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestCampaignResourceSync:
    @respx.mock
    def test_fetch_request_url(self):
        respx.post(f"{BASE_URL}/v1/campaign/external/campaign-request-url").respond(
            200, json={"url": "https://birdeye.com/campaign/123"}
        )
        resource = CampaignResource(_sync_transport())
        req = CampaignRequestUrlRequest(business_id="100018055", customer_id=39870987)
        result = resource.fetch_request_url(data=req)
        assert result is not None

    @respx.mock
    def test_set_default_review_sources(self):
        respx.post(f"{BASE_URL}/v1/campaign/external/default-review-sources").respond(200, json={"success": True})
        resource = CampaignResource(_sync_transport())
        req = DefaultReviewSourcesRequest(business_id="100018055", review_sources=["google"])
        result = resource.set_default_review_sources(data=req)
        assert result is not None


class TestCampaignResourceAsync:
    @respx.mock
    async def test_fetch_request_url(self):
        respx.post(f"{BASE_URL}/v1/campaign/external/campaign-request-url").respond(
            200, json={"url": "https://birdeye.com/campaign/456"}
        )
        resource = AsyncCampaignResource(_async_transport())
        req = CampaignRequestUrlRequest(business_id="100018055", customer_id=12345)
        result = await resource.fetch_request_url(data=req)
        assert result is not None

    @respx.mock
    async def test_set_default_review_sources(self):
        respx.post(f"{BASE_URL}/v1/campaign/external/default-review-sources").respond(200, json={"success": True})
        resource = AsyncCampaignResource(_async_transport())
        req = DefaultReviewSourcesRequest(business_id="100018055", review_sources=["yelp"])
        result = await resource.set_default_review_sources(data=req)
        assert result is not None
