import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.custom_fields import CustomField
from birdeye.resources.custom_fields import AsyncCustomFieldsResource, CustomFieldsResource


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
        respx.post(f"{BASE_URL}/v1/business/public/custom-fields/getList").respond(
            200, json={"items": [], "total": 0}
        )
        resource = CustomFieldsResource(_sync_transport())
        result = resource.list()
        assert result is not None

    @respx.mock
    def test_associate(self):
        from birdeye.models.custom_fields import AssociateCustomFieldRequest

        respx.put(f"{BASE_URL}/v1/business/public/custom-fields/associate").respond(200, json={"success": True})
        resource = CustomFieldsResource(_sync_transport())
        req = AssociateCustomFieldRequest(business_number=1234567890, field_id=376, field_value="Green")
        result = resource.associate(data=req)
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
