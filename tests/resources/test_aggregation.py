import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.aggregation import AddAggregationLinkRequest
from birdeye.resources.aggregation import AggregationResource, AsyncAggregationResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestAggregationResourceSync:
    @respx.mock
    def test_get_sources(self):
        respx.get(f"{BASE_URL}/v1/aggregation/business/123").respond(200, json=[{"aggregationId": "a1", "sourceAlias": "google"}])
        resource = AggregationResource(_sync_transport())
        result = resource.get_sources(business_id="123")
        assert result is not None

    @respx.mock
    def test_get_sources_lite(self):
        respx.get(f"{BASE_URL}/v1/survey/reviewsites-alias").respond(200, json=[{"alias": "google", "name": "Google"}])
        resource = AggregationResource(_sync_transport())
        result = resource.get_sources_lite(business_id="123")
        assert result is not None

    @respx.mock
    def test_add_url(self):
        respx.post(f"{BASE_URL}/v1/aggregation/business/123").respond(200, json={"aggregationId": "new1"})
        resource = AggregationResource(_sync_transport())
        req = AddAggregationLinkRequest(source_alias="citysearch", url="http://citysearch.com/biz/test")
        result = resource.add_url(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_delete_url(self):
        respx.delete(f"{BASE_URL}/v1/aggregation/business/123/aggregation/agg1").respond(200, json={})
        resource = AggregationResource(_sync_transport())
        resource.delete_url(business_id="123", aggregation_id="agg1")


class TestAggregationResourceAsync:
    @respx.mock
    async def test_get_sources(self):
        respx.get(f"{BASE_URL}/v1/aggregation/business/456").respond(200, json=[{"sourceAlias": "yelp"}])
        resource = AsyncAggregationResource(_async_transport())
        result = await resource.get_sources(business_id="456")
        assert result is not None

    @respx.mock
    async def test_get_sources_lite(self):
        respx.get(f"{BASE_URL}/v1/survey/reviewsites-alias").respond(200, json=[{"alias": "yelp"}])
        resource = AsyncAggregationResource(_async_transport())
        result = await resource.get_sources_lite(business_id="456")
        assert result is not None

    @respx.mock
    async def test_add_url(self):
        respx.post(f"{BASE_URL}/v1/aggregation/business/456").respond(200, json={"aggregationId": "new2"})
        resource = AsyncAggregationResource(_async_transport())
        req = AddAggregationLinkRequest(source_alias="yelp", url="http://yelp.com/biz/test")
        result = await resource.add_url(business_id="456", data=req)
        assert result is not None

    @respx.mock
    async def test_delete_url(self):
        respx.delete(f"{BASE_URL}/v1/aggregation/business/456/aggregation/agg2").respond(200, json={})
        resource = AsyncAggregationResource(_async_transport())
        await resource.delete_url(business_id="456", aggregation_id="agg2")
