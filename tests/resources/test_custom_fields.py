import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.custom_fields import (
    AssociateCustomFieldRequest,
    CreateCustomCardRequest,
    CreateCustomFieldRequest,
    CustomField,
    CustomFieldListRequest,
    UpdateCustomFieldRequest,
)
from birdeye.resources.custom_fields import (
    AsyncCustomFieldsResource,
    CustomFieldsResource,
)

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestCustomFieldsResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/public/custom-fields/get/376").respond(
            200, json={"fieldId": 376, "fieldName": "colours", "type": "DROPDOWN_MULTI"}
        )
        resource = CustomFieldsResource(_sync_transport())
        result = resource.get(field_id="376")
        assert isinstance(result, CustomField)
        assert result.field_id == 376

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/public/custom-fields/delete/376").respond(200, json={})
        resource = CustomFieldsResource(_sync_transport())
        resource.delete(field_id="376")

    @respx.mock
    def test_list(self):
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/getList").respond(200, json={"items": [], "total": 0})
        resource = CustomFieldsResource(_sync_transport())
        result = resource.list()
        assert result is not None

    @respx.mock
    def test_associate(self):
        respx.put(f"{BASE_URL}/v1/business/public/custom-fields/associate").respond(200, json={"success": True})
        resource = CustomFieldsResource(_sync_transport())
        req = AssociateCustomFieldRequest(business_number=1234567890, field_id=376, field_value="Green")
        result = resource.associate(data=req)
        assert result is not None

    @respx.mock
    def test_create(self):
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/create").respond(200, json={"fieldId": 400})
        resource = CustomFieldsResource(_sync_transport())
        req = CreateCustomFieldRequest(field_name="favorite_color", type="TEXT")
        result = resource.create(data=req)
        assert result is not None

    @respx.mock
    def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/public/custom-fields/update/376").respond(200, json={"fieldId": 376})
        resource = CustomFieldsResource(_sync_transport())
        req = UpdateCustomFieldRequest(field_description="Updated desc")
        result = resource.update(field_id="376", data=req)
        assert result is not None

    @respx.mock
    def test_get_with_location(self):
        respx.get(f"{BASE_URL}/v1/business/public/custom-fields/get/376").respond(
            200, json={"fieldId": 376, "fieldName": "colours", "type": "DROPDOWN"}
        )
        resource = CustomFieldsResource(_sync_transport())
        result = resource.get(field_id="376", location_biz_number="biz-1")
        assert isinstance(result, CustomField)

    @respx.mock
    def test_list_with_params(self):
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/getList").respond(200, json={"items": []})
        resource = CustomFieldsResource(_sync_transport())
        req = CustomFieldListRequest(page=0, size=25, search_str="color")
        result = resource.list(location_biz_number="biz-1", data=req)
        assert result is not None

    @respx.mock
    def test_create_custom_card(self):
        respx.post(f"{BASE_URL}/v1/business/public/card").respond(200, json={"cardId": 1})
        resource = CustomFieldsResource(_sync_transport())
        req = CreateCustomCardRequest(title="My Card", description="A test card")
        result = resource.create_custom_card(data=req)
        assert result is not None


class TestCustomFieldsResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/public/custom-fields/get/376").respond(
            200, json={"fieldId": 376, "fieldName": "colours", "type": "TEXT"}
        )
        resource = AsyncCustomFieldsResource(_async_transport())
        result = await resource.get(field_id="376")
        assert isinstance(result, CustomField)
        assert result.field_id == 376

    @respx.mock
    async def test_get_with_location(self):
        respx.get(f"{BASE_URL}/v1/business/public/custom-fields/get/376").respond(
            200, json={"fieldId": 376, "fieldName": "colours", "type": "TEXT"}
        )
        resource = AsyncCustomFieldsResource(_async_transport())
        result = await resource.get(field_id="376", location_biz_number="biz-1")
        assert isinstance(result, CustomField)

    @respx.mock
    async def test_create(self):
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/create").respond(200, json={"fieldId": 500})
        resource = AsyncCustomFieldsResource(_async_transport())
        req = CreateCustomFieldRequest(field_name="async_field", type="TEXT")
        result = await resource.create(data=req)
        assert result is not None

    @respx.mock
    async def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/public/custom-fields/update/377").respond(200, json={"fieldId": 377})
        resource = AsyncCustomFieldsResource(_async_transport())
        req = UpdateCustomFieldRequest(is_hidden="false")
        result = await resource.update(field_id="377", data=req)
        assert result is not None

    @respx.mock
    async def test_list(self):
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/getList").respond(200, json={"items": []})
        resource = AsyncCustomFieldsResource(_async_transport())
        result = await resource.list(location_biz_number="biz-1")
        assert result is not None

    @respx.mock
    async def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/public/custom-fields/delete/376").respond(200, json={})
        resource = AsyncCustomFieldsResource(_async_transport())
        await resource.delete(field_id="376")

    @respx.mock
    async def test_associate(self):
        respx.put(f"{BASE_URL}/v1/business/public/custom-fields/associate").respond(200, json={})
        resource = AsyncCustomFieldsResource(_async_transport())
        req = AssociateCustomFieldRequest(business_number=999, field_id=376, field_value="Blue")
        result = await resource.associate(data=req)
        assert result is not None

    @respx.mock
    async def test_create_custom_card(self):
        respx.post(f"{BASE_URL}/v1/business/public/card").respond(200, json={"cardId": 2})
        resource = AsyncCustomFieldsResource(_async_transport())
        req = CreateCustomCardRequest(title="Async Card")
        result = await resource.create_custom_card(data=req)
        assert result is not None
