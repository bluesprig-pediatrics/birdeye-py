import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.google_services import (
    CreateServiceRequest,
    DeleteServicesRequest,
    GetServicesRequest,
    UpdateServiceRequest,
)
from birdeye.resources.google_services import AsyncGoogleServicesResource, GoogleServicesResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestGoogleServicesResourceSync:
    @respx.mock
    def test_create_service(self):
        respx.post(f"{BASE_URL}/v1/google-services/service/create").respond(200, json={"serviceId": "SERV001"})
        resource = GoogleServicesResource(_sync_transport())
        data = CreateServiceRequest(name="Customer Service", price=100.0, currency_code="USD")
        result = resource.create_service(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_services(self):
        respx.post(f"{BASE_URL}/v1/google-services/services").respond(200, json={"services": []})
        resource = GoogleServicesResource(_sync_transport())
        data = GetServicesRequest(search="Customer")
        result = resource.get_services(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_delete_services(self):
        respx.post(f"{BASE_URL}/v1/google-services/service/delete").respond(200, json={"deleted": 2})
        resource = GoogleServicesResource(_sync_transport())
        data = DeleteServicesRequest(service_ids=["SERV001", "SERV002"])
        result = resource.delete_services(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_location_mapping(self):
        respx.get(f"{BASE_URL}/v1/google-services/service/location-mapping").respond(200, json={})
        resource = GoogleServicesResource(_sync_transport())
        result = resource.get_location_mapping(business_id="biz-1")
        assert result is not None


class TestGoogleServicesResourceAsync:
    @respx.mock
    async def test_create_service(self):
        respx.post(f"{BASE_URL}/v1/google-services/service/create").respond(200, json={"serviceId": "SERV002"})
        resource = AsyncGoogleServicesResource(_async_transport())
        data = CreateServiceRequest(name="Hair Care", duration=60)
        result = await resource.create_service(business_id="biz-2", data=data)
        assert result is not None
