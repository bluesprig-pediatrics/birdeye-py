import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.listing import (
    ListingDatapointsRequest,
    ListingInsightsRequest,
    ListingKeywordsRequest,
    MenuDetailsRequest,
)
from birdeye.resources.listing import AsyncListingResource, ListingResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestListingResourceSync:
    @respx.mock
    def test_fix(self):
        respx.post(f"{BASE_URL}/v1/listing/fix").respond(200, json={"status": "fixed"})
        resource = ListingResource(_sync_transport())
        result = resource.fix(b_id="biz-1")
        assert result is not None

    @respx.mock
    def test_get_status(self):
        respx.get(f"{BASE_URL}/v1/listing/status/location").respond(200, json={"status": "active"})
        resource = ListingResource(_sync_transport())
        result = resource.get_status(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_insights(self):
        respx.post(f"{BASE_URL}/v1/listing/insights").respond(200, json={"insights": []})
        resource = ListingResource(_sync_transport())
        data = ListingInsightsRequest(business_numbers=[123], start_date="2022-01-01", end_date="2022-12-31")
        result = resource.get_insights(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_gmb_attributes(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/gmb-attributes-list").respond(200, json={"attributes": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_gmb_attributes(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/get").respond(200, json={"businessNumber": "biz-1"})
        resource = ListingResource(_sync_transport())
        result = resource.get(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_deactivate(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-1/deactivate").respond(200, json={"status": "deactivated"})
        resource = ListingResource(_sync_transport())
        result = resource.deactivate(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_menu_details(self):
        respx.post(f"{BASE_URL}/v1/listing/menu-details").respond(200, json={"menus": []})
        resource = ListingResource(_sync_transport())
        data = MenuDetailsRequest(business_numbers=[123456])
        result = resource.get_menu_details(data=data)
        assert result is not None


class TestListingResourceAsync:
    @respx.mock
    async def test_get_status(self):
        respx.get(f"{BASE_URL}/v1/listing/status/location").respond(200, json={"status": "active"})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_status(business_number="biz-2")
        assert result is not None
