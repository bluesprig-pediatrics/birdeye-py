import pytest
import respx

from birdeye._exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)
from birdeye._transport import AsyncTransport, SyncTransport

BASE_URL = "https://api.birdeye.com/resources"


class TestSyncTransport:
    def _make_transport(self) -> SyncTransport:
        return SyncTransport(
            api_key="test-key",
            base_url=BASE_URL,
            timeout=10.0,
            max_retries=0,
        )

    @respx.mock
    def test_get_request(self):
        route = respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123", "name": "Test"})
        transport = self._make_transport()
        result = transport.request("GET", "/v1/business/123")
        assert result == {"businessId": "123", "name": "Test"}
        assert route.called
        assert route.calls[0].request.headers["x-api-key"] == "test-key"

    @respx.mock
    def test_post_with_json_body(self):
        route = respx.post(f"{BASE_URL}/v1/business/456/search").respond(200, json={"results": []})
        transport = self._make_transport()
        result = transport.request(
            "POST",
            "/v1/business/456/search",
            json={"searchStr": "test"},
        )
        assert result == {"results": []}
        assert route.called

    @respx.mock
    def test_query_params(self):
        route = respx.get(f"{BASE_URL}/v1/business/child/all").respond(200, json=[])
        transport = self._make_transport()
        transport.request("GET", "/v1/business/child/all", params={"pid": "789"})
        assert route.called
        assert route.calls[0].request.url.params["pid"] == "789"

    @respx.mock
    def test_authentication_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(401, json={"code": 88, "message": "Invalid API key"})
        transport = self._make_transport()
        with pytest.raises(AuthenticationError) as exc_info:
            transport.request("GET", "/v1/test")
        assert exc_info.value.error_code == 88

    @respx.mock
    def test_rate_limit_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(
            429,
            json={"code": 89, "message": "Rate limit exceeded"},
            headers={"Retry-After": "30"},
        )
        transport = self._make_transport()
        with pytest.raises(RateLimitError) as exc_info:
            transport.request("GET", "/v1/test")
        assert exc_info.value.retry_after == 30.0

    @respx.mock
    def test_not_found_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(404, json={"code": 0, "message": "Not found"})
        transport = self._make_transport()
        with pytest.raises(NotFoundError):
            transport.request("GET", "/v1/test")

    @respx.mock
    def test_validation_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(400, json={"code": 1, "message": "Bad request"})
        transport = self._make_transport()
        with pytest.raises(ValidationError):
            transport.request("GET", "/v1/test")

    @respx.mock
    def test_generic_api_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(500, json={"code": 999, "message": "Server error"})
        transport = self._make_transport()
        with pytest.raises(APIError) as exc_info:
            transport.request("GET", "/v1/test")
        assert exc_info.value.status_code == 500


class TestAsyncTransport:
    def _make_transport(self) -> AsyncTransport:
        return AsyncTransport(
            api_key="test-key",
            base_url=BASE_URL,
            timeout=10.0,
            max_retries=0,
        )

    @respx.mock
    async def test_get_request(self):
        route = respx.get(f"{BASE_URL}/v1/business/123").respond(200, json={"businessId": "123"})
        transport = self._make_transport()
        result = await transport.request("GET", "/v1/business/123")
        assert result == {"businessId": "123"}
        assert route.called
        assert route.calls[0].request.headers["x-api-key"] == "test-key"

    @respx.mock
    async def test_rate_limit_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(
            429,
            json={"code": 89, "message": "Rate limit exceeded"},
            headers={"Retry-After": "15"},
        )
        transport = self._make_transport()
        with pytest.raises(RateLimitError) as exc_info:
            await transport.request("GET", "/v1/test")
        assert exc_info.value.retry_after == 15.0

    @respx.mock
    async def test_generic_api_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(500, json={"code": 500, "message": "Server error"})
        transport = self._make_transport()
        with pytest.raises(APIError) as exc_info:
            await transport.request("GET", "/v1/test")
        assert exc_info.value.status_code == 500

    @respx.mock
    async def test_empty_response(self):
        respx.get(f"{BASE_URL}/v1/test").respond(200, content=b"")
        transport = self._make_transport()
        result = await transport.request("GET", "/v1/test")
        assert result is None

    @respx.mock
    async def test_rate_limit_retry_success(self):
        """Async retry: first call returns 429, second returns 200."""
        import httpx as _httpx

        call_count = 0

        def side_effect(request):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return _httpx.Response(429, json={"code": 89, "message": "Rate limit"}, headers={"Retry-After": "0"})
            return _httpx.Response(200, json={"ok": True})

        respx.get(f"{BASE_URL}/v1/test").mock(side_effect=side_effect)
        transport = AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=1)
        result = await transport.request("GET", "/v1/test")
        assert result == {"ok": True}
        assert call_count == 2

    @respx.mock
    async def test_5xx_retry_success(self):
        """Async retry: first call returns 500, second returns 200."""
        import httpx as _httpx

        call_count = 0

        def side_effect(request):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return _httpx.Response(500, json={"code": 500, "message": "Server error"})
            return _httpx.Response(200, json={"recovered": True})

        respx.get(f"{BASE_URL}/v1/test").mock(side_effect=side_effect)
        transport = AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=1)
        result = await transport.request("GET", "/v1/test")
        assert result == {"recovered": True}
        assert call_count == 2


class TestSyncTransportRetry:
    @respx.mock
    def test_rate_limit_retry_success(self):
        """Sync retry: first call returns 429, second returns 200."""
        import httpx as _httpx

        call_count = 0

        def side_effect(request):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return _httpx.Response(429, json={"code": 89, "message": "Rate limit"}, headers={"Retry-After": "0"})
            return _httpx.Response(200, json={"ok": True})

        respx.get(f"{BASE_URL}/v1/test").mock(side_effect=side_effect)
        transport = SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=1)
        result = transport.request("GET", "/v1/test")
        assert result == {"ok": True}
        assert call_count == 2

    @respx.mock
    def test_5xx_retry_success(self):
        """Sync retry: first call returns 500, second returns 200."""
        import httpx as _httpx

        call_count = 0

        def side_effect(request):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return _httpx.Response(500, json={"code": 500, "message": "Server error"})
            return _httpx.Response(200, json={"recovered": True})

        respx.get(f"{BASE_URL}/v1/test").mock(side_effect=side_effect)
        transport = SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=1)
        result = transport.request("GET", "/v1/test")
        assert result == {"recovered": True}
        assert call_count == 2

    @respx.mock
    def test_empty_response(self):
        respx.get(f"{BASE_URL}/v1/test").respond(200, content=b"")
        transport = SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)
        result = transport.request("GET", "/v1/test")
        assert result is None

    @respx.mock
    def test_rate_limit_error_no_retry_after(self):
        """Sync retry: 429 with no Retry-After header."""
        import httpx as _httpx

        call_count = 0

        def side_effect(request):
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return _httpx.Response(429, json={"code": 89, "message": "Rate limit"})
            return _httpx.Response(200, json={"ok": True})

        respx.get(f"{BASE_URL}/v1/test").mock(side_effect=side_effect)
        transport = SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=1)
        result = transport.request("GET", "/v1/test")
        assert result == {"ok": True}

    @respx.mock
    def test_json_parse_error_in_error_response(self):
        """Test that non-JSON error response is handled gracefully."""
        respx.get(f"{BASE_URL}/v1/test").respond(500, content=b"Internal Server Error")
        transport = SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)
        with pytest.raises(APIError):
            transport.request("GET", "/v1/test")
