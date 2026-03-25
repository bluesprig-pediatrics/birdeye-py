import pytest
import respx

from birdeye import AsyncBirdEye, BirdEye


BASE_URL = "https://api.birdeye.com/resources"


class TestBirdEye:
    def test_requires_api_key(self):
        with pytest.raises(TypeError):
            BirdEye()  # type: ignore[call-arg]

    def test_creates_with_api_key(self):
        client = BirdEye(api_key="test-key")
        assert client.business is not None
        client.close()

    def test_custom_base_url(self):
        client = BirdEye(api_key="test-key", base_url="https://custom.api.com")
        client.close()

    def test_context_manager(self):
        with BirdEye(api_key="test-key") as client:
            assert client.business is not None

    @respx.mock
    def test_resource_uses_transport(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123"})
        with BirdEye(api_key="test-key") as client:
            result = client.business.get(business_id="123")
            assert result.business_id == "123"


class TestAsyncBirdEye:
    async def test_creates_with_api_key(self):
        client = AsyncBirdEye(api_key="test-key")
        assert client.business is not None
        await client.close()

    async def test_async_context_manager(self):
        async with AsyncBirdEye(api_key="test-key") as client:
            assert client.business is not None

    @respx.mock
    async def test_resource_uses_transport(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123"})
        async with AsyncBirdEye(api_key="test-key") as client:
            result = await client.business.get(business_id="123")
            assert result.business_id == "123"
