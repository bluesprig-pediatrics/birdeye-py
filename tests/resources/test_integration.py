import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.integration import (
    AddBusinessIntegrationMappingRequest,
    IntegrationProperty,
)
from birdeye.resources.integration import AsyncIntegrationResource, IntegrationResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestIntegrationResourceSync:
    @respx.mock
    def test_add_business_integration_mapping(self):
        respx.put(f"{BASE_URL}/v1/integrations/add/businessintegrationmapping").respond(200, json={"status": "ok"})
        resource = IntegrationResource(_sync_transport())
        props = [IntegrationProperty(property_key="location_id", property_value="12345")]
        data = AddBusinessIntegrationMappingRequest(
            business_number=166015909542313,
            integration_group_id=12345,
            active=True,
            integration_properties=props,
        )
        result = resource.add_business_integration_mapping(data=data)
        assert result is not None

    @respx.mock
    def test_add_business_integration_mapping_minimal(self):
        respx.put(f"{BASE_URL}/v1/integrations/add/businessintegrationmapping").respond(200, json={})
        resource = IntegrationResource(_sync_transport())
        data = AddBusinessIntegrationMappingRequest(business_number=123, active=False)
        result = resource.add_business_integration_mapping(data=data)
        assert result is not None


class TestIntegrationResourceAsync:
    @respx.mock
    async def test_add_business_integration_mapping(self):
        respx.put(f"{BASE_URL}/v1/integrations/add/businessintegrationmapping").respond(200, json={"status": "ok"})
        resource = AsyncIntegrationResource(_async_transport())
        data = AddBusinessIntegrationMappingRequest(business_number=999, integration_group_id=42, active=True)
        result = await resource.add_business_integration_mapping(data=data)
        assert result is not None
