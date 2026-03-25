import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.resources._base import AsyncResource, SyncResource

BASE_URL = "https://api.birdeye.com/resources"


def _make_transport() -> SyncTransport:
    return SyncTransport(
        api_key="test-key",
        base_url=BASE_URL,
        timeout=10.0,
        max_retries=0,
    )


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestSyncResource:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/test/123").respond(200, json={"id": "123"})
        resource = SyncResource(_make_transport())
        result = resource._get("/v1/test/123")
        assert result == {"id": "123"}

    @respx.mock
    def test_post(self):
        respx.post(f"{BASE_URL}/v1/test").respond(200, json={"ok": True})
        resource = SyncResource(_make_transport())
        result = resource._post("/v1/test", json={"name": "x"})
        assert result == {"ok": True}

    @respx.mock
    def test_put(self):
        respx.put(f"{BASE_URL}/v1/test/123").respond(200, json={"updated": True})
        resource = SyncResource(_make_transport())
        result = resource._put("/v1/test/123", json={"name": "y"})
        assert result == {"updated": True}

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/test/123").respond(200, json={"deleted": True})
        resource = SyncResource(_make_transport())
        result = resource._delete("/v1/test/123")
        assert result == {"deleted": True}


class TestAsyncResource:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/test/123").respond(200, json={"id": "123"})
        resource = AsyncResource(_async_transport())
        result = await resource._get("/v1/test/123")
        assert result == {"id": "123"}

    @respx.mock
    async def test_post(self):
        respx.post(f"{BASE_URL}/v1/test").respond(200, json={"ok": True})
        resource = AsyncResource(_async_transport())
        result = await resource._post("/v1/test", json={"name": "x"})
        assert result == {"ok": True}

    @respx.mock
    async def test_put(self):
        respx.put(f"{BASE_URL}/v1/test/123").respond(200, json={"updated": True})
        resource = AsyncResource(_async_transport())
        result = await resource._put("/v1/test/123", json={"name": "y"})
        assert result == {"updated": True}

    @respx.mock
    async def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/test/123").respond(200, json={"deleted": True})
        resource = AsyncResource(_async_transport())
        result = await resource._delete("/v1/test/123")
        assert result == {"deleted": True}
