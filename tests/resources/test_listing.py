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


    @respx.mock
    def test_get_datapoints(self):
        respx.post(f"{BASE_URL}/v1/listing/report/impressions/datapoints").respond(200, json={"data": []})
        resource = ListingResource(_sync_transport())
        data = ListingDatapointsRequest(business_numbers=[123])
        result = resource.get_datapoints(business_id="biz-1", report_type="impressions", data=data)
        assert result is not None

    @respx.mock
    def test_get_gmb_attributes_with_params(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/gmb-attributes-list").respond(200, json={"attributes": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_gmb_attributes(business_number="biz-1", category_id="cat1", country_code="US")
        assert result is not None

    @respx.mock
    def test_get_apple_attributes(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/apple-location-attributes-list").respond(200, json={"attributes": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_apple_attributes(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_apple_action_links(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/apple-action-links").respond(200, json={"links": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_apple_action_links(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_category_list(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/category-list").respond(200, json={"categories": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_category_list(business_number="biz-1", source_name="google", country_code="US")
        assert result is not None

    @respx.mock
    def test_create(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-1/create").respond(200, json={"status": "created"})
        resource = ListingResource(_sync_transport())
        result = resource.create(business_number="biz-1", json={"name": "Test Business"})
        assert result is not None

    @respx.mock
    def test_update(self):
        respx.put(f"{BASE_URL}/v1/listing/biz-1/update").respond(200, json={"status": "updated"})
        resource = ListingResource(_sync_transport())
        result = resource.update(business_number="biz-1", json={"name": "Updated Business"})
        assert result is not None

    @respx.mock
    def test_get_more_hours_type(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/more-hours-type").respond(200, json={"types": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_more_hours_type(business_number="biz-1", channel="GOOGLE")
        assert result is not None

    @respx.mock
    def test_get_more_hours_type_no_channel(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-1/more-hours-type").respond(200, json={"types": []})
        resource = ListingResource(_sync_transport())
        result = resource.get_more_hours_type(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_gmb_keywords(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-1/gmb/keywords").respond(200, json={"keywords": []})
        resource = ListingResource(_sync_transport())
        data = ListingKeywordsRequest(business_numbers=[123], limit=10)
        result = resource.get_gmb_keywords(business_number="biz-1", data=data)
        assert result is not None


class TestListingResourceAsync:
    @respx.mock
    async def test_get_status(self):
        respx.get(f"{BASE_URL}/v1/listing/status/location").respond(200, json={"status": "active"})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_status(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_fix(self):
        respx.post(f"{BASE_URL}/v1/listing/fix").respond(200, json={"status": "fixed"})
        resource = AsyncListingResource(_async_transport())
        result = await resource.fix(b_id="biz-1")
        assert result is not None

    @respx.mock
    async def test_get_insights(self):
        respx.post(f"{BASE_URL}/v1/listing/insights").respond(200, json={"insights": []})
        resource = AsyncListingResource(_async_transport())
        data = ListingInsightsRequest(business_numbers=[123])
        result = await resource.get_insights(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    async def test_get_datapoints(self):
        respx.post(f"{BASE_URL}/v1/listing/report/clicks/datapoints").respond(200, json={"data": []})
        resource = AsyncListingResource(_async_transport())
        data = ListingDatapointsRequest(business_numbers=[123])
        result = await resource.get_datapoints(business_id="biz-1", report_type="clicks", data=data)
        assert result is not None

    @respx.mock
    async def test_get_gmb_attributes(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/gmb-attributes-list").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_gmb_attributes(business_number="biz-2", category_id="cat1", country_code="US")
        assert result is not None

    @respx.mock
    async def test_get_apple_attributes(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/apple-location-attributes-list").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_apple_attributes(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_apple_action_links(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/apple-action-links").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_apple_action_links(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_category_list(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/category-list").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_category_list(business_number="biz-2", source_name="yelp", country_code="US")
        assert result is not None

    @respx.mock
    async def test_create(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-2/create").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.create(business_number="biz-2", json={"name": "Test"})
        assert result is not None

    @respx.mock
    async def test_update(self):
        respx.put(f"{BASE_URL}/v1/listing/biz-2/update").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.update(business_number="biz-2", json={"name": "Updated"})
        assert result is not None

    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/get").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_more_hours_type(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/more-hours-type").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_more_hours_type(business_number="biz-2", channel="GOOGLE")
        assert result is not None

    @respx.mock
    async def test_get_more_hours_type_no_channel(self):
        respx.get(f"{BASE_URL}/v1/listing/biz-2/more-hours-type").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.get_more_hours_type(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_gmb_keywords(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-2/gmb/keywords").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        data = ListingKeywordsRequest(business_numbers=[123])
        result = await resource.get_gmb_keywords(business_number="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_deactivate(self):
        respx.post(f"{BASE_URL}/v1/listing/biz-2/deactivate").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        result = await resource.deactivate(business_number="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_menu_details(self):
        respx.post(f"{BASE_URL}/v1/listing/menu-details").respond(200, json={})
        resource = AsyncListingResource(_async_transport())
        data = MenuDetailsRequest(business_numbers=[123])
        result = await resource.get_menu_details(data=data)
        assert result is not None
