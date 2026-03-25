import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.competitor import AggregationUrlRequest, CompetitorInsightRequest, CompetitorReviewRequest, CreateCompetitorEnterpriseRequest
from birdeye.resources.competitor import AsyncCompetitorResource, CompetitorResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestCompetitorResourceSync:
    @respx.mock
    def test_get_competitor_businesses(self):
        respx.get(f"{BASE_URL}/v1/business/ent-1/child").respond(200, json=[{"businessId": "comp-1"}])
        resource = CompetitorResource(_sync_transport())
        result = resource.get_competitor_businesses(enterprise_business_number="ent-1")
        assert result is not None

    @respx.mock
    def test_get_business_competitors(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/competitors").respond(200, json=[{"competitorId": 123}])
        resource = CompetitorResource(_sync_transport())
        result = resource.get_business_competitors(business_id="biz-1")
        assert result is not None

    @respx.mock
    def test_create_competitor_enterprise(self):
        respx.post(f"{BASE_URL}/v1/signup/competitor/biz-2").respond(200, json={"businessId": "new-comp"})
        resource = CompetitorResource(_sync_transport())
        data = CreateCompetitorEnterpriseRequest(business_name="Test Comp", type="Product")
        result = resource.create_competitor_enterprise(business_number="biz-2", data=data)
        assert result is not None

    @respx.mock
    def test_add_aggregation_url(self):
        respx.post(f"{BASE_URL}/v1/aggregation/competitor/acc-1/biz-3").respond(200, json={"status": "ok"})
        resource = CompetitorResource(_sync_transport())
        data = AggregationUrlRequest(source_alias="yelp", url="http://yelp.com/test")
        result = resource.add_aggregation_url(comp_account_id="acc-1", business_number="biz-3", data=data)
        assert result is not None

    @respx.mock
    def test_get_insight_themes(self):
        respx.post(f"{BASE_URL}/v1/competitors/competitive-insight/themes/biz-4").respond(200, json={"themes": []})
        resource = CompetitorResource(_sync_transport())
        data = CompetitorInsightRequest(source_type="review", start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_insight_themes(business_number="biz-4", data=data)
        assert result is not None


class TestCompetitorResourceAsync:
    @respx.mock
    async def test_get_business_competitors(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/competitors").respond(200, json=[])
        resource = AsyncCompetitorResource(_async_transport())
        result = await resource.get_business_competitors(business_id="biz-1")
        assert result is not None
