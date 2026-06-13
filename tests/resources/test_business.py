import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.business import (
    Address,
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
    HierarchyMapping,
    ImpressionsRequest,
    ProfileTab,
    UpdateBusinessRequest,
)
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
            200, json={"totalCount": 1, "startIndex": 0, "count": 25, "items": [{"businessId": "789", "name": "Found"}]}
        )
        resource = BusinessResource(_sync_transport())
        result = resource.search(business_number="456", search_str="Found")
        assert isinstance(result, BusinessSearchResult)
        assert result.total_count == 1

    @respx.mock
    def test_search_with_sort(self):
        respx.post(f"{BASE_URL}/v1/business/456/search").respond(
            200, json={"totalCount": 0, "startIndex": 0, "count": 25, "items": []}
        )
        resource = BusinessResource(_sync_transport())
        result = resource.search(business_number="456", search_str="Test", sort_by="name", sort_order="asc")
        assert isinstance(result, BusinessSearchResult)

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

    @respx.mock
    def test_get_children_live_shape(self):
        # Mirrors the live /v1/business/child/all payload: integer `id`,
        # a nested `address` object, and an `alias`.
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(
            200,
            json=[
                {
                    "id": 174958056794547,
                    "name": "Trumpet Behavioral Health, a division of BlueSprig",
                    "alias": "Brentwood",
                    "address": {
                        "address1": "8650 Brentwood Blvd",
                        "city": "Brentwood",
                        "state": "CA",
                        "zip": "94513",
                        "countryCode": "US",
                        "latitude": 3792624470,
                        "longitude": -12168957270,
                    },
                    "status": "active",
                }
            ],
        )
        resource = BusinessResource(_sync_transport())
        result = resource.get_children(parent_id="169350687609016")
        assert len(result) == 1
        child = result[0]
        assert child.business_id == "174958056794547"
        assert child.alias == "Brentwood"
        assert isinstance(child.address, Address)
        assert child.address.city == "Brentwood"

    @respx.mock
    def test_get_live_int_business_id(self):
        # The live single-business endpoint returns businessId as an integer.
        respx.get(f"{BASE_URL}/v1/business/172246121535419").respond(
            200, json={"businessId": 172246121535419, "name": "BlueSprig Kingwood"}
        )
        resource = BusinessResource(_sync_transport())
        result = resource.get(business_id="172246121535419")
        assert result.business_id == "172246121535419"

    @respx.mock
    def test_create(self):
        respx.post(f"{BASE_URL}/v1/signup/reseller/subaccount").respond(200, json={"businessId": "new-biz"})
        resource = BusinessResource(_sync_transport())
        req = CreateBusinessRequest(business_name="New Biz", zip="94105", type="SMB", phone="555-1234")
        result = resource.create(reseller_id="r1", email_id="admin@test.com", data=req)
        assert isinstance(result, Business)

    @respx.mock
    def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123", "name": "Updated"})
        resource = BusinessResource(_sync_transport())
        req = UpdateBusinessRequest(name="Updated", phone="555-9999")
        result = resource.update(business_id="123", data=req)
        assert isinstance(result, Business)

    @respx.mock
    def test_update_status(self):
        respx.put(f"{BASE_URL}/v1/business/123/status").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        resource.update_status(business_id="123", status="active")

    @respx.mock
    def test_update_profile_tabs(self):
        respx.post(f"{BASE_URL}/v1/business/tabs").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        tabs = [ProfileTab(tab_type="review", label="Reviews", show_on_profile=1)]
        resource.update_profile_tabs(business_id="123", tabs=tabs)

    @respx.mock
    def test_get_hierarchy(self):
        respx.get(f"{BASE_URL}/v1/business/123/hierarchy").respond(200, json={"hierarchy": {}})
        resource = BusinessResource(_sync_transport())
        result = resource.get_hierarchy(business_id="123")
        assert result is not None

    @respx.mock
    def test_update_hierarchy(self):
        respx.post(f"{BASE_URL}/v1/business/business-hierarchy/location/update-mapping/123").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        req = HierarchyMapping()
        resource.update_hierarchy(business_id="123", data=req)

    @respx.mock
    def test_get_custom_card(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/profile/customcard").respond(200, json={"card": {}})
        resource = BusinessResource(_sync_transport())
        result = resource.get_custom_card(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_timezones(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/timezones").respond(200, json={"timezones": []})
        resource = BusinessResource(_sync_transport())
        result = resource.get_timezones(business_number="biz-1")
        assert result is not None

    @respx.mock
    def test_get_impressions(self):
        respx.post(f"{BASE_URL}/v1/business/biz-1/birdeye/impressions").respond(200, json={"impressions": []})
        resource = BusinessResource(_sync_transport())
        req = ImpressionsRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = resource.get_impressions(business_number="biz-1", data=req)
        assert result is not None

    @respx.mock
    def test_get_children_empty(self):
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        result = resource.get_children(parent_id="999")
        assert result == []


class TestBusinessResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123", "name": "Test"})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get(business_id="123")
        assert isinstance(result, Business)
        assert result.business_id == "123"

    @respx.mock
    async def test_create(self):
        respx.post(f"{BASE_URL}/v1/signup/reseller/subaccount").respond(200, json={"businessId": "async-biz"})
        resource = AsyncBusinessResource(_async_transport())
        req = CreateBusinessRequest(business_name="Async Biz", zip="10001", type="SMB", phone="555-2222")
        result = await resource.create(reseller_id="r1", email_id="admin@test.com", data=req)
        assert isinstance(result, Business)

    @respx.mock
    async def test_search(self):
        respx.post(f"{BASE_URL}/v1/business/456/search").respond(
            200, json={"totalCount": 0, "startIndex": 0, "count": 25, "items": []}
        )
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.search(business_number="456", search_str="Test", sort_by="name", sort_order="asc")
        assert isinstance(result, BusinessSearchResult)

    @respx.mock
    async def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123"})
        resource = AsyncBusinessResource(_async_transport())
        req = UpdateBusinessRequest(name="Async Updated")
        result = await resource.update(business_id="123", data=req)
        assert isinstance(result, Business)

    @respx.mock
    async def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/123").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        await resource.delete(business_id="123")

    @respx.mock
    async def test_update_status(self):
        respx.put(f"{BASE_URL}/v1/business/123/status").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        await resource.update_status(business_id="123", status="inactive")

    @respx.mock
    async def test_get_children(self):
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(200, json=[{"businessId": "child1"}])
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get_children(parent_id="999")
        assert isinstance(result, list)

    @respx.mock
    async def test_get_children_empty(self):
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get_children(parent_id="999")
        assert result == []

    @respx.mock
    async def test_update_profile_tabs(self):
        respx.post(f"{BASE_URL}/v1/business/tabs").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        tabs = [ProfileTab(tab_type="review", label="Reviews")]
        await resource.update_profile_tabs(business_id="123", tabs=tabs)

    @respx.mock
    async def test_get_hierarchy(self):
        respx.get(f"{BASE_URL}/v1/business/123/hierarchy").respond(200, json={"hierarchy": {}})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get_hierarchy(business_id="123")
        assert result is not None

    @respx.mock
    async def test_update_hierarchy(self):
        respx.post(f"{BASE_URL}/v1/business/business-hierarchy/location/update-mapping/123").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        req = HierarchyMapping()
        await resource.update_hierarchy(business_id="123", data=req)

    @respx.mock
    async def test_get_custom_card(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/profile/customcard").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get_custom_card(business_number="biz-1")
        assert result is not None

    @respx.mock
    async def test_get_timezones(self):
        respx.get(f"{BASE_URL}/v1/business/biz-1/timezones").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get_timezones(business_number="biz-1")
        assert result is not None

    @respx.mock
    async def test_get_impressions(self):
        respx.post(f"{BASE_URL}/v1/business/biz-1/birdeye/impressions").respond(200, json={})
        resource = AsyncBusinessResource(_async_transport())
        req = ImpressionsRequest(business_numbers=[123], start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.get_impressions(business_number="biz-1", data=req)
        assert result is not None
