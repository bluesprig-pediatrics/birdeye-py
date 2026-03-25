import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.business import Business, BusinessSearchResult
from birdeye.resources.business import AsyncBusinessResource, BusinessResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestBusinessResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123", "name": "Test"})
        resource = BusinessResource(_sync_transport())
        result = resource.get(business_id="123")
        assert isinstance(result, Business)
        assert result.business_id == "123"

    @respx.mock
    def test_search(self):
        respx.post(f"{BASE_URL}/v1/business/456/search").respond(
            200, json={"totalCount": 1, "startIndex": 0, "count": 25,
                       "items": [{"businessId": "789", "name": "Found"}]})
        resource = BusinessResource(_sync_transport())
        result = resource.search(business_number="456", search_str="Found")
        assert isinstance(result, BusinessSearchResult)
        assert result.total_count == 1

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/123").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        resource.delete(business_id="123")

    @respx.mock
    def test_get_child_businesses(self):
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(200, json=[{"businessId": "child1"}])
        resource = BusinessResource(_sync_transport())
        result = resource.get_children(parent_id="999")
        assert isinstance(result, list)


class TestBusinessResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123", "name": "Test"})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get(business_id="123")
        assert isinstance(result, Business)
        assert result.business_id == "123"
