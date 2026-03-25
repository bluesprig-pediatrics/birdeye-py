# BirdEye Python Client Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a full-coverage, typed Python REST API client for BirdEye's 153 endpoints with Pydantic models, sync+async support, and auto-pagination.

**Architecture:** Resource-per-module pattern with shared transport layer. Each of 26 API categories gets its own resource class and model module. `httpx` provides sync+async HTTP, Pydantic v2 for request/response models. Two client entry points (`BirdEye` sync, `AsyncBirdEye` async) share identical interfaces.

**Tech Stack:** Python 3.10+, httpx, pydantic v2, uv, ruff, pyright, pytest, pytest-asyncio, respx

**Spec:** `docs/superpowers/specs/2026-03-25-birdeye-python-client-design.md`
**API Data:** `birdeye_api_endpoints.json` (153 endpoints), `birdeye_api_raw.apib` (full API Blueprint)

---

## Phase 1: Project Scaffolding & Core Infrastructure

### Task 1: Initialize project with uv

**Files:**
- Create: `pyproject.toml`
- Create: `src/birdeye/__init__.py`
- Create: `src/birdeye/py.typed`

- [ ] **Step 1: Initialize uv project**

```bash
cd /Users/mpellon/dev/birdeye.py
uv init --lib --name birdeye-py
```

- [ ] **Step 2: Configure pyproject.toml**

Replace contents of `pyproject.toml`:

```toml
[project]
name = "birdeye-py"
version = "0.1.0"
description = "Typed Python client for the BirdEye REST API"
readme = "README.md"
requires-python = ">=3.10"
license = "MIT"
dependencies = [
    "httpx>=0.27",
    "pydantic>=2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-asyncio>=0.24",
    "respx>=0.22",
    "ruff>=0.8",
    "pyright>=1.1",
    "pytest-cov>=6.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/birdeye"]

[tool.pytest.ini_options]
testpaths = ["tests"]
asyncio_mode = "auto"

[tool.ruff]
target-version = "py310"
src = ["src"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B", "SIM", "TCH"]

[tool.pyright]
pythonVersion = "3.10"
typeCheckingMode = "strict"
venvPath = "."
venv = ".venv"
```

- [ ] **Step 3: Create src layout**

```bash
mkdir -p src/birdeye/resources src/birdeye/models tests/resources tests/models tests/fixtures
touch src/birdeye/py.typed
```

- [ ] **Step 4: Create `__init__.py` and `conftest.py`**

`src/birdeye/__init__.py`:
```python
"""Typed Python client for the BirdEye REST API."""
```

`tests/conftest.py`:
```python
"""Shared test fixtures."""

import pytest

from birdeye._transport import AsyncTransport, SyncTransport

BASE_URL = "https://api.birdeye.com/resources"


@pytest.fixture
def base_url() -> str:
    return BASE_URL


@pytest.fixture
def sync_transport() -> SyncTransport:
    return SyncTransport(
        api_key="test-key",
        base_url=BASE_URL,
        timeout=10.0,
        max_retries=0,
    )


@pytest.fixture
def async_transport() -> AsyncTransport:
    return AsyncTransport(
        api_key="test-key",
        base_url=BASE_URL,
        timeout=10.0,
        max_retries=0,
    )
```

- [ ] **Step 5: Install dependencies**

```bash
uv sync --all-extras
```

- [ ] **Step 6: Verify setup**

```bash
uv run python -c "import birdeye; print('OK')"
```

Expected: `OK`

- [ ] **Step 7: Commit**

```bash
git init
git add pyproject.toml src/ tests/ uv.lock
git commit -m "chore: initialize birdeye-py project with uv"
```

---

### Task 2: Exceptions module

**Files:**
- Create: `src/birdeye/_exceptions.py`
- Create: `tests/test_exceptions.py`

- [ ] **Step 1: Write failing tests**

`tests/test_exceptions.py`:
```python
from birdeye._exceptions import (
    APIError,
    AuthenticationError,
    BirdEyeError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)


def test_birdeye_error_is_base():
    err = BirdEyeError("something broke")
    assert isinstance(err, Exception)
    assert str(err) == "something broke"


def test_api_error_carries_status_and_code():
    err = APIError(
        message="Bad thing",
        status_code=500,
        error_code=99,
    )
    assert err.status_code == 500
    assert err.error_code == 99
    assert err.message == "Bad thing"
    assert isinstance(err, BirdEyeError)


def test_authentication_error():
    err = AuthenticationError(
        message="Invalid API key",
        status_code=401,
        error_code=88,
    )
    assert isinstance(err, APIError)
    assert err.error_code == 88


def test_rate_limit_error_exposes_retry_after():
    err = RateLimitError(
        message="Rate limit exceeded",
        status_code=429,
        error_code=89,
        retry_after=30.0,
    )
    assert err.retry_after == 30.0
    assert isinstance(err, APIError)


def test_not_found_error():
    err = NotFoundError(
        message="Not found",
        status_code=404,
        error_code=0,
    )
    assert isinstance(err, APIError)


def test_validation_error():
    err = ValidationError(
        message="Bad request",
        status_code=400,
        error_code=1,
    )
    assert isinstance(err, APIError)
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/test_exceptions.py -v
```

Expected: FAIL (import errors)

- [ ] **Step 3: Implement exceptions**

`src/birdeye/_exceptions.py`:
```python
"""Exception hierarchy for BirdEye API errors."""


class BirdEyeError(Exception):
    """Base exception for all BirdEye errors."""


class APIError(BirdEyeError):
    """Error returned by the BirdEye API."""

    def __init__(
        self,
        *,
        message: str,
        status_code: int,
        error_code: int,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)


class AuthenticationError(APIError):
    """Invalid or missing API key (error code 88)."""


class RateLimitError(APIError):
    """Rate limit exceeded (HTTP 429, error code 89)."""

    def __init__(
        self,
        *,
        message: str,
        status_code: int,
        error_code: int,
        retry_after: float | None = None,
    ) -> None:
        self.retry_after = retry_after
        super().__init__(
            message=message,
            status_code=status_code,
            error_code=error_code,
        )


class NotFoundError(APIError):
    """Resource not found (HTTP 404)."""


class ValidationError(APIError):
    """Bad request / validation error (HTTP 400)."""
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/test_exceptions.py -v
```

Expected: 6 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/_exceptions.py tests/test_exceptions.py
git commit -m "feat: add exception hierarchy for BirdEye API errors"
```

---

### Task 3: Types and enums module

**Files:**
- Create: `src/birdeye/_types.py`
- Create: `tests/test_types.py`

- [ ] **Step 1: Write failing tests**

`tests/test_types.py`:
```python
from birdeye._types import HttpMethod, SortOrder


def test_http_methods():
    assert HttpMethod.GET == "GET"
    assert HttpMethod.POST == "POST"
    assert HttpMethod.PUT == "PUT"
    assert HttpMethod.DELETE == "DELETE"


def test_sort_order():
    assert SortOrder.ASC == "ASC"
    assert SortOrder.DESC == "DESC"
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/test_types.py -v
```

Expected: FAIL

- [ ] **Step 3: Implement types**

`src/birdeye/_types.py`:
```python
"""Shared type aliases and enums."""

from enum import StrEnum
from typing import Any


class HttpMethod(StrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"


class SortOrder(StrEnum):
    ASC = "ASC"
    DESC = "DESC"


# Type alias for JSON-serializable data
JsonDict = dict[str, Any]
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/test_types.py -v
```

Expected: 2 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/_types.py tests/test_types.py
git commit -m "feat: add shared types and enums"
```

---

### Task 4: Base model with camelCase alias generation

**Files:**
- Create: `src/birdeye/models/_base.py`
- Create: `src/birdeye/models/__init__.py`
- Create: `tests/models/__init__.py`
- Create: `tests/models/test_base.py`

- [ ] **Step 1: Write failing tests**

`tests/models/__init__.py`: empty file

`tests/models/test_base.py`:
```python
from birdeye.models._base import BirdEyeModel


class SampleModel(BirdEyeModel):
    first_name: str
    last_name: str
    business_id: str | None = None


def test_snake_to_camel_serialization():
    m = SampleModel(first_name="John", last_name="Doe")
    data = m.model_dump(by_alias=True)
    assert data["firstName"] == "John"
    assert data["lastName"] == "Doe"


def test_camel_to_snake_deserialization():
    m = SampleModel.model_validate(
        {"firstName": "John", "lastName": "Doe", "businessId": "123"}
    )
    assert m.first_name == "John"
    assert m.last_name == "Doe"
    assert m.business_id == "123"


def test_populate_by_name():
    m = SampleModel(first_name="John", last_name="Doe")
    assert m.first_name == "John"


def test_extra_fields_allowed():
    m = SampleModel.model_validate(
        {"firstName": "John", "lastName": "Doe", "unknownField": "value"}
    )
    assert m.first_name == "John"
    # Extra field accessible via model_extra
    assert m.model_extra is not None
    assert m.model_extra["unknownField"] == "value"
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/models/test_base.py -v
```

Expected: FAIL

- [ ] **Step 3: Implement base model**

`src/birdeye/models/__init__.py`:
```python
"""Pydantic models for BirdEye API requests and responses."""

from birdeye.models._base import BirdEyeModel

__all__ = ["BirdEyeModel"]
```

`src/birdeye/models/_base.py`:
```python
"""Base Pydantic model with camelCase alias generation."""

from pydantic import BaseModel, ConfigDict


def _to_camel(snake: str) -> str:
    """Convert snake_case to camelCase."""
    parts = snake.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


class BirdEyeModel(BaseModel):
    """Base model for all BirdEye API models.

    Converts between snake_case (Python) and camelCase (API) automatically.
    Allows extra fields for forward compatibility.
    """

    model_config = ConfigDict(
        populate_by_name=True,
        alias_generator=_to_camel,
        extra="allow",
    )
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/models/test_base.py -v
```

Expected: 4 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/models/ tests/models/
git commit -m "feat: add BirdEyeModel base with camelCase alias generation"
```

---

### Task 5: Transport layer (sync + async)

**Files:**
- Create: `src/birdeye/_transport.py`
- Create: `tests/test_transport.py`

- [ ] **Step 1: Write failing tests**

`tests/test_transport.py`:
```python
import httpx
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
        route = respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123", "name": "Test"}
        )
        transport = self._make_transport()
        result = transport.request("GET", "/v1/business/123")
        assert result == {"businessId": "123", "name": "Test"}
        assert route.called
        assert route.calls[0].request.headers["x-api-key"] == "test-key"

    @respx.mock
    def test_post_with_json_body(self):
        route = respx.post(f"{BASE_URL}/v1/business/456/search").respond(
            200, json={"results": []}
        )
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
        route = respx.get(f"{BASE_URL}/v1/business/child/all").respond(
            200, json=[]
        )
        transport = self._make_transport()
        transport.request("GET", "/v1/business/child/all", params={"pid": "789"})
        assert route.called
        assert route.calls[0].request.url.params["pid"] == "789"

    @respx.mock
    def test_authentication_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(
            401, json={"code": 88, "message": "Invalid API key"}
        )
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
        respx.get(f"{BASE_URL}/v1/test").respond(
            404, json={"code": 0, "message": "Not found"}
        )
        transport = self._make_transport()
        with pytest.raises(NotFoundError):
            transport.request("GET", "/v1/test")

    @respx.mock
    def test_validation_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(
            400, json={"code": 1, "message": "Bad request"}
        )
        transport = self._make_transport()
        with pytest.raises(ValidationError):
            transport.request("GET", "/v1/test")

    @respx.mock
    def test_generic_api_error(self):
        respx.get(f"{BASE_URL}/v1/test").respond(
            500, json={"code": 999, "message": "Server error"}
        )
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
        route = respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123"}
        )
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
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/test_transport.py -v
```

Expected: FAIL

- [ ] **Step 3: Implement transport**

`src/birdeye/_transport.py`:
```python
"""Sync and async HTTP transport for BirdEye API."""

from __future__ import annotations

import time
from typing import Any

import httpx

from birdeye._exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)


def _raise_for_status(response: httpx.Response) -> None:
    """Parse error response and raise appropriate exception."""
    if response.is_success:
        return

    try:
        body = response.json()
        code = body.get("code", 0)
        message = body.get("message", response.reason_phrase or "Unknown error")
    except Exception:
        code = 0
        message = response.reason_phrase or "Unknown error"

    status = response.status_code

    if status == 401 or code == 88:
        raise AuthenticationError(
            message=message, status_code=status, error_code=code
        )
    if status == 429 or code == 89:
        retry_after_raw = response.headers.get("Retry-After")
        retry_after = float(retry_after_raw) if retry_after_raw else None
        raise RateLimitError(
            message=message,
            status_code=status,
            error_code=code,
            retry_after=retry_after,
        )
    if status == 404:
        raise NotFoundError(message=message, status_code=status, error_code=code)
    if status == 400:
        raise ValidationError(
            message=message, status_code=status, error_code=code
        )

    raise APIError(message=message, status_code=status, error_code=code)


class SyncTransport:
    """Synchronous HTTP transport using httpx.Client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        timeout: float,
        max_retries: int,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        headers = {"x-api-key": api_key, **(default_headers or {})}
        self._client = httpx.Client(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
        )
        self._max_retries = max_retries

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                response = self._client.request(
                    method, path, params=params, json=json, headers=headers
                )
                _raise_for_status(response)
                if not response.content:
                    return None
                return response.json()
            except RateLimitError as e:
                last_exc = e
                if attempt < self._max_retries:
                    wait = e.retry_after or (2**attempt)
                    time.sleep(wait)
                    continue
                raise
            except APIError as e:
                last_exc = e
                if e.status_code >= 500 and attempt < self._max_retries:
                    time.sleep(2**attempt)
                    continue
                raise

        raise last_exc  # type: ignore[misc]

    def close(self) -> None:
        self._client.close()


class AsyncTransport:
    """Asynchronous HTTP transport using httpx.AsyncClient."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        timeout: float,
        max_retries: int,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        headers = {"x-api-key": api_key, **(default_headers or {})}
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
        )
        self._max_retries = max_retries

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        import asyncio

        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                response = await self._client.request(
                    method, path, params=params, json=json, headers=headers
                )
                _raise_for_status(response)
                if not response.content:
                    return None
                return response.json()
            except RateLimitError as e:
                last_exc = e
                if attempt < self._max_retries:
                    wait = e.retry_after or (2**attempt)
                    await asyncio.sleep(wait)
                    continue
                raise
            except APIError as e:
                last_exc = e
                if e.status_code >= 500 and attempt < self._max_retries:
                    await asyncio.sleep(2**attempt)
                    continue
                raise

        raise last_exc  # type: ignore[misc]

    async def close(self) -> None:
        await self._client.aclose()
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/test_transport.py -v
```

Expected: 10 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/_transport.py tests/test_transport.py
git commit -m "feat: add sync and async HTTP transport with retry and error mapping"
```

---

### Task 6: Base resource class

**Files:**
- Create: `src/birdeye/resources/__init__.py`
- Create: `src/birdeye/resources/_base.py`
- Create: `tests/resources/__init__.py`
- Create: `tests/resources/test_base.py`

- [ ] **Step 1: Write failing tests**

`tests/resources/__init__.py`: empty file

`tests/resources/test_base.py`:
```python
import respx

from birdeye._transport import SyncTransport
from birdeye.resources._base import SyncResource


BASE_URL = "https://api.birdeye.com/resources"


def _make_transport() -> SyncTransport:
    return SyncTransport(
        api_key="test-key",
        base_url=BASE_URL,
        timeout=10.0,
        max_retries=0,
    )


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
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/resources/test_base.py -v
```

Expected: FAIL

- [ ] **Step 3: Implement base resource**

`src/birdeye/resources/__init__.py`:
```python
"""Resource classes for BirdEye API endpoints."""
```

`src/birdeye/resources/_base.py`:
```python
"""Base resource classes for sync and async API access."""

from __future__ import annotations

from typing import Any

from birdeye._transport import AsyncTransport, SyncTransport


class SyncResource:
    """Base class for synchronous resource classes."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def _get(
        self, path: str, *, params: dict[str, Any] | None = None
    ) -> Any:
        return self._transport.request("GET", path, params=params)

    def _post(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
    ) -> Any:
        return self._transport.request("POST", path, params=params, json=json)

    def _put(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
    ) -> Any:
        return self._transport.request("PUT", path, params=params, json=json)

    def _delete(
        self, path: str, *, params: dict[str, Any] | None = None
    ) -> Any:
        return self._transport.request("DELETE", path, params=params)


class AsyncResource:
    """Base class for asynchronous resource classes."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def _get(
        self, path: str, *, params: dict[str, Any] | None = None
    ) -> Any:
        return await self._transport.request("GET", path, params=params)

    async def _post(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
    ) -> Any:
        return await self._transport.request(
            "POST", path, params=params, json=json
        )

    async def _put(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
    ) -> Any:
        return await self._transport.request(
            "PUT", path, params=params, json=json
        )

    async def _delete(
        self, path: str, *, params: dict[str, Any] | None = None
    ) -> Any:
        return await self._transport.request("DELETE", path, params=params)
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/resources/test_base.py -v
```

Expected: 4 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/resources/ tests/resources/
git commit -m "feat: add base resource classes for sync and async"
```

---

### Task 7: Pagination

**Files:**
- Create: `src/birdeye/_pagination.py`
- Create: `tests/test_pagination.py`

- [ ] **Step 1: Write failing tests**

`tests/test_pagination.py`:
```python
from unittest.mock import MagicMock

from birdeye._pagination import PaginatedResponse, PageIterator
from birdeye.models._base import BirdEyeModel


class Item(BirdEyeModel):
    name: str


def test_paginated_response_fields():
    resp = PaginatedResponse[Item](
        items=[Item(name="a"), Item(name="b")],
        total_count=10,
        start_index=0,
        count=2,
    )
    assert len(resp.items) == 2
    assert resp.total_count == 10
    assert resp.has_more is True


def test_paginated_response_no_more():
    resp = PaginatedResponse[Item](
        items=[Item(name="a")],
        total_count=1,
        start_index=0,
        count=1,
    )
    assert resp.has_more is False


def test_page_iterator():
    """Test that PageIterator fetches pages until exhausted."""
    call_count = 0

    def fetcher(start_index: int, count: int) -> PaginatedResponse[Item]:
        nonlocal call_count
        call_count += 1
        if start_index == 0:
            return PaginatedResponse[Item](
                items=[Item(name="a"), Item(name="b")],
                total_count=3,
                start_index=0,
                count=2,
            )
        else:
            return PaginatedResponse[Item](
                items=[Item(name="c")],
                total_count=3,
                start_index=2,
                count=2,
            )

    first_page = fetcher(0, 2)
    iterator = PageIterator(first_page=first_page, fetcher=fetcher, count=2)
    items = list(iterator)
    assert [i.name for i in items] == ["a", "b", "c"]
    assert call_count == 2  # initial + 1 follow-up


def test_page_iterator_single_page():
    """No follow-up fetches when first page contains all items."""
    first_page = PaginatedResponse[Item](
        items=[Item(name="a")],
        total_count=1,
        start_index=0,
        count=10,
    )
    fetcher = MagicMock()
    iterator = PageIterator(first_page=first_page, fetcher=fetcher, count=10)
    items = list(iterator)
    assert [i.name for i in items] == ["a"]
    fetcher.assert_not_called()
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
uv run pytest tests/test_pagination.py -v
```

Expected: FAIL

- [ ] **Step 3: Implement pagination**

`src/birdeye/_pagination.py`:
```python
"""Pagination support for BirdEye API list endpoints."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import AsyncIterator, Callable, Generic, Iterator, TypeVar

from birdeye.models._base import BirdEyeModel

T = TypeVar("T", bound=BirdEyeModel)

MAX_WINDOW = 100_000


@dataclass
class PaginatedResponse(Generic[T]):
    """A page of results from a paginated endpoint."""

    items: list[T]
    total_count: int
    start_index: int
    count: int

    @property
    def has_more(self) -> bool:
        return self.start_index + len(self.items) < self.total_count


class PageIterator(Generic[T]):
    """Synchronous iterator that auto-paginates through all pages."""

    def __init__(
        self,
        *,
        first_page: PaginatedResponse[T],
        fetcher: Callable[[int, int], PaginatedResponse[T]],
        count: int,
    ) -> None:
        self._first_page = first_page
        self._fetcher = fetcher
        self._count = count

    def __iter__(self) -> Iterator[T]:
        page = self._first_page
        yield from page.items

        while page.has_more:
            next_start = page.start_index + len(page.items)
            if next_start + self._count > MAX_WINDOW:
                break
            page = self._fetcher(next_start, self._count)
            yield from page.items


class AsyncPageIterator(Generic[T]):
    """Asynchronous iterator that auto-paginates through all pages."""

    def __init__(
        self,
        *,
        first_page: PaginatedResponse[T],
        fetcher: Callable,  # async callable
        count: int,
    ) -> None:
        self._first_page = first_page
        self._fetcher = fetcher
        self._count = count

    async def __aiter__(self) -> AsyncIterator[T]:
        page = self._first_page
        for item in page.items:
            yield item

        while page.has_more:
            next_start = page.start_index + len(page.items)
            if next_start + self._count > MAX_WINDOW:
                break
            page = await self._fetcher(next_start, self._count)
            for item in page.items:
                yield item
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
uv run pytest tests/test_pagination.py -v
```

Expected: 4 passed

- [ ] **Step 5: Commit**

```bash
git add src/birdeye/_pagination.py tests/test_pagination.py
git commit -m "feat: add pagination support with sync and async iterators"
```

---

### Task 8: Client entry points (BirdEye + AsyncBirdEye)

**Files:**
- Create: `src/birdeye/_base_client.py`
- Create: `src/birdeye/client.py`
- Modify: `src/birdeye/__init__.py`
- Create: `tests/test_client.py`

- [ ] **Step 1: Write failing tests**

`tests/test_client.py`:
```python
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
        respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123"}
        )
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
        respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123"}
        )
        async with AsyncBirdEye(api_key="test-key") as client:
            result = await client.business.get(business_id="123")
            assert result.business_id == "123"
```

Note: These tests depend on `BusinessResource` existing (Task 9). They will be run after Task 9.

- [ ] **Step 2: Implement base client**

`src/birdeye/_base_client.py`:
```python
"""Shared client configuration."""

from __future__ import annotations

DEFAULT_BASE_URL = "https://api.birdeye.com/resources"
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 2
```

- [ ] **Step 3: Implement client entry points**

`src/birdeye/client.py`:
```python
"""BirdEye sync and async client entry points."""

from __future__ import annotations

from typing import Self

from birdeye._base_client import (
    DEFAULT_BASE_URL,
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT,
)
from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.resources.business import AsyncBusinessResource, BusinessResource


class BirdEye:
    """Synchronous BirdEye API client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self._transport = SyncTransport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )
        self.business = BusinessResource(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncBirdEye:
    """Asynchronous BirdEye API client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self._transport = AsyncTransport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            default_headers=default_headers,
        )
        self.business = AsyncBusinessResource(self._transport)

    async def close(self) -> None:
        await self._transport.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
```

Note: The client starts with only `business` — each resource task (Phase 2) will add its resource attribute here.

- [ ] **Step 4: Update `__init__.py`**

`src/birdeye/__init__.py`:
```python
"""Typed Python client for the BirdEye REST API."""

from birdeye.client import AsyncBirdEye, BirdEye

__all__ = ["AsyncBirdEye", "BirdEye"]
```

- [ ] **Step 5: Commit (tests run after Task 9)**

```bash
git add src/birdeye/_base_client.py src/birdeye/client.py src/birdeye/__init__.py tests/test_client.py
git commit -m "feat: add BirdEye and AsyncBirdEye client entry points"
```

---

## Phase 2: First Resource (Business) — Proves the Pattern

### Task 9: Business models + resource (sync + async)

This is the template task. Every subsequent resource task follows this exact pattern.

**Files:**
- Create: `src/birdeye/models/business.py`
- Create: `src/birdeye/resources/business.py`
- Create: `tests/models/test_business.py`
- Create: `tests/resources/test_business.py`
- Create: `tests/fixtures/business/` (JSON fixtures)

**Reference:** `birdeye_api_endpoints.json` → `groups.Business` (13 endpoints)

- [ ] **Step 1: Create JSON fixtures from API Blueprint samples**

`tests/fixtures/business/get.json`:
```json
{
  "businessId": "123456",
  "name": "Test Business",
  "phone": "408-555-1234",
  "address": "123 Main St",
  "city": "San Jose",
  "state": "CA",
  "zip": "95101",
  "countryCode": "US"
}
```

`tests/fixtures/business/search.json`:
```json
{
  "totalCount": 2,
  "startIndex": 0,
  "count": 25,
  "items": [
    {"businessId": "123", "name": "Business One"},
    {"businessId": "456", "name": "Business Two"}
  ]
}
```

- [ ] **Step 2: Write model tests**

`tests/models/test_business.py`:
```python
from birdeye.models.business import (
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
)


def test_business_from_api_response():
    data = {
        "businessId": "123",
        "name": "Test Biz",
        "phone": "408-555-1234",
        "city": "San Jose",
    }
    biz = Business.model_validate(data)
    assert biz.business_id == "123"
    assert biz.name == "Test Biz"
    assert biz.city == "San Jose"


def test_business_serializes_to_camel():
    biz = Business(business_id="123", name="Test")
    data = biz.model_dump(by_alias=True, exclude_none=True)
    assert "businessId" in data
    assert "business_id" not in data


def test_create_business_request():
    req = CreateBusinessRequest(
        business_name="New Biz",
        zip="95101",
        type="restaurant",
        phone="408-555-0000",
    )
    data = req.model_dump(by_alias=True)
    assert data["businessName"] == "New Biz"


def test_business_search_result():
    data = {
        "totalCount": 1,
        "startIndex": 0,
        "count": 10,
        "items": [{"businessId": "123", "name": "Biz"}],
    }
    result = BusinessSearchResult.model_validate(data)
    assert result.total_count == 1
    assert len(result.items) == 1
    assert result.items[0].business_id == "123"
```

- [ ] **Step 3: Run model tests to verify they fail**

```bash
uv run pytest tests/models/test_business.py -v
```

Expected: FAIL

- [ ] **Step 4: Implement business models**

`src/birdeye/models/business.py`:
```python
"""Models for Business API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class Business(BirdEyeModel):
    """A BirdEye business entity."""

    business_id: str | None = None
    name: str | None = None
    phone: str | None = None
    address: str | None = None
    address2: str | None = None
    city: str | None = None
    state: str | None = None
    zip: str | None = None
    country_code: str | None = None
    website: str | None = None
    email_id: str | None = None
    type: str | None = None
    status: str | None = None


class CreateBusinessRequest(BirdEyeModel):
    """Request body for creating a business."""

    business_name: str
    zip: str
    type: str
    phone: str
    country_code: str | None = None


class UpdateBusinessRequest(BirdEyeModel):
    """Request body for updating a business."""

    name: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    zip: str | None = None
    website: str | None = None
    email_id: str | None = None


class BusinessSearchRequest(BirdEyeModel):
    """Request body for searching businesses."""

    search_str: str
    page_size: int = 25
    start_index: int = 0
    sort_by: str | None = None
    sort_order: str | None = None


class BusinessSearchResult(BirdEyeModel):
    """Paginated business search results."""

    items: list[Business] = []
    total_count: int = 0
    start_index: int = 0
    count: int = 0


class ProfileTab(BirdEyeModel):
    """A public profile tab configuration."""

    tab_type: str
    label: str
    show_on_profile: int = 0
    show_on_website: int = 0
    show_on_facebook: int = 0
    url: str | None = None


class HierarchyMapping(BirdEyeModel):
    """Hierarchy mapping data (fields are dynamic key-value pairs)."""
    pass


class ImpressionsRequest(BirdEyeModel):
    """Request body for getting Birdeye impressions."""

    business_numbers: list[int]
    start_date: str
    end_date: str
    limit: int = 5
    order: str = "desc"
    sortby: str = "location"
    start_index: int = 0
```

- [ ] **Step 5: Run model tests to verify they pass**

```bash
uv run pytest tests/models/test_business.py -v
```

Expected: 4 passed

- [ ] **Step 6: Write resource tests**

`tests/resources/test_business.py`:
```python
import json

import pytest
import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.business import Business, BusinessSearchResult
from birdeye.resources.business import AsyncBusinessResource, BusinessResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(
        api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0
    )


def _async_transport() -> AsyncTransport:
    return AsyncTransport(
        api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0
    )


class TestBusinessResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123", "name": "Test"}
        )
        resource = BusinessResource(_sync_transport())
        result = resource.get(business_id="123")
        assert isinstance(result, Business)
        assert result.business_id == "123"

    @respx.mock
    def test_search(self):
        respx.post(f"{BASE_URL}/v1/business/456/search").respond(
            200,
            json={
                "totalCount": 1,
                "startIndex": 0,
                "count": 25,
                "items": [{"businessId": "789", "name": "Found"}],
            },
        )
        resource = BusinessResource(_sync_transport())
        result = resource.search(business_number="456", search_str="Found")
        assert isinstance(result, BusinessSearchResult)
        assert result.total_count == 1

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/123").respond(200, json={})
        resource = BusinessResource(_sync_transport())
        resource.delete(business_id="123")  # Should not raise

    @respx.mock
    def test_get_child_businesses(self):
        respx.get(f"{BASE_URL}/v1/business/child/all").respond(
            200, json=[{"businessId": "child1"}]
        )
        resource = BusinessResource(_sync_transport())
        result = resource.get_children(parent_id="999")
        assert isinstance(result, list)


class TestBusinessResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123").respond(
            200, json={"businessId": "123", "name": "Test"}
        )
        resource = AsyncBusinessResource(_async_transport())
        result = await resource.get(business_id="123")
        assert isinstance(result, Business)
        assert result.business_id == "123"
```

- [ ] **Step 7: Run resource tests to verify they fail**

```bash
uv run pytest tests/resources/test_business.py -v
```

Expected: FAIL

- [ ] **Step 8: Implement business resource**

`src/birdeye/resources/business.py`:
```python
"""Business API resource (13 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.business import (
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
    HierarchyMapping,
    ImpressionsRequest,
    ProfileTab,
    UpdateBusinessRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class BusinessResource(SyncResource):
    """Synchronous business operations."""

    def create(
        self, *, reseller_id: str, email_id: str, data: CreateBusinessRequest
    ) -> Business:
        return Business.model_validate(
            self._post(
                "/v1/signup/reseller/subaccount",
                params={"rid": reseller_id, "email_id": email_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def search(
        self,
        *,
        business_number: str,
        search_str: str,
        page_size: int = 25,
        start_index: int = 0,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> BusinessSearchResult:
        body: dict[str, Any] = {
            "searchStr": search_str,
            "pageSize": page_size,
            "startIndex": start_index,
        }
        if sort_by:
            body["sortBy"] = sort_by
        if sort_order:
            body["sortOrder"] = sort_order
        return BusinessSearchResult.model_validate(
            self._post(f"/v1/business/{business_number}/search", json=body)
        )

    def get(self, *, business_id: str) -> Business:
        return Business.model_validate(
            self._get(f"/v1/business/{business_id}")
        )

    def update(
        self, *, business_id: str, data: UpdateBusinessRequest
    ) -> Business:
        return Business.model_validate(
            self._put(
                f"/v1/business/{business_id}",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def delete(self, *, business_id: str) -> None:
        self._delete(f"/v1/business/{business_id}")

    def update_status(
        self, *, business_id: str, status: str
    ) -> None:
        self._put(
            f"/v1/business/{business_id}/status",
            params={"astatus": status},
        )

    def get_children(self, *, parent_id: str) -> list[Business]:
        data = self._get("/v1/business/child/all", params={"pid": parent_id})
        if isinstance(data, list):
            return [Business.model_validate(item) for item in data]
        return []

    def update_profile_tabs(
        self, *, business_id: str, tabs: list[ProfileTab]
    ) -> None:
        self._post(
            "/v1/business/tabs",
            params={"businessId": business_id},
            json={"profileTabs": [t.model_dump(by_alias=True) for t in tabs]},
        )

    def get_hierarchy(self, *, business_id: str) -> Any:
        return self._get(f"/v1/business/{business_id}/hierarchy")

    def update_hierarchy(
        self, *, business_id: str, data: HierarchyMapping
    ) -> None:
        self._post(
            f"/v1/business/business-hierarchy/location/update-mapping/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_custom_card(self, *, business_number: str) -> Any:
        return self._get(
            f"/v1/business/{business_number}/profile/customcard"
        )

    def get_timezones(self, *, business_number: str) -> Any:
        return self._get(f"/v1/business/{business_number}/timezones")

    def get_impressions(
        self, *, business_number: str, data: ImpressionsRequest
    ) -> Any:
        return self._post(
            f"/v1/business/{business_number}/birdeye/impressions",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncBusinessResource(AsyncResource):
    """Asynchronous business operations."""

    async def create(
        self, *, reseller_id: str, email_id: str, data: CreateBusinessRequest
    ) -> Business:
        return Business.model_validate(
            await self._post(
                "/v1/signup/reseller/subaccount",
                params={"rid": reseller_id, "email_id": email_id},
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def search(
        self,
        *,
        business_number: str,
        search_str: str,
        page_size: int = 25,
        start_index: int = 0,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> BusinessSearchResult:
        body: dict[str, Any] = {
            "searchStr": search_str,
            "pageSize": page_size,
            "startIndex": start_index,
        }
        if sort_by:
            body["sortBy"] = sort_by
        if sort_order:
            body["sortOrder"] = sort_order
        return BusinessSearchResult.model_validate(
            await self._post(f"/v1/business/{business_number}/search", json=body)
        )

    async def get(self, *, business_id: str) -> Business:
        return Business.model_validate(
            await self._get(f"/v1/business/{business_id}")
        )

    async def update(
        self, *, business_id: str, data: UpdateBusinessRequest
    ) -> Business:
        return Business.model_validate(
            await self._put(
                f"/v1/business/{business_id}",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def delete(self, *, business_id: str) -> None:
        await self._delete(f"/v1/business/{business_id}")

    async def update_status(
        self, *, business_id: str, status: str
    ) -> None:
        await self._put(
            f"/v1/business/{business_id}/status",
            params={"astatus": status},
        )

    async def get_children(self, *, parent_id: str) -> list[Business]:
        data = await self._get(
            "/v1/business/child/all", params={"pid": parent_id}
        )
        if isinstance(data, list):
            return [Business.model_validate(item) for item in data]
        return []

    async def update_profile_tabs(
        self, *, business_id: str, tabs: list[ProfileTab]
    ) -> None:
        await self._post(
            "/v1/business/tabs",
            params={"businessId": business_id},
            json={"profileTabs": [t.model_dump(by_alias=True) for t in tabs]},
        )

    async def get_hierarchy(self, *, business_id: str) -> Any:
        return await self._get(f"/v1/business/{business_id}/hierarchy")

    async def update_hierarchy(
        self, *, business_id: str, data: HierarchyMapping
    ) -> None:
        await self._post(
            f"/v1/business/business-hierarchy/location/update-mapping/{business_id}",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_custom_card(self, *, business_number: str) -> Any:
        return await self._get(
            f"/v1/business/{business_number}/profile/customcard"
        )

    async def get_timezones(self, *, business_number: str) -> Any:
        return await self._get(f"/v1/business/{business_number}/timezones")

    async def get_impressions(
        self, *, business_number: str, data: ImpressionsRequest
    ) -> Any:
        return await self._post(
            f"/v1/business/{business_number}/birdeye/impressions",
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
```

- [ ] **Step 9: Run all tests**

```bash
uv run pytest tests/ -v
```

Expected: All tests pass (models, resources, client)

- [ ] **Step 10: Commit**

```bash
git add src/birdeye/models/business.py src/birdeye/resources/business.py tests/models/test_business.py tests/resources/test_business.py tests/fixtures/
git commit -m "feat: add Business resource with 13 endpoints (sync + async)"
```

---

## Phase 3: Remaining Resources (24 categories)

Each task below follows the **exact same pattern** as Task 9: models → model tests → resource (sync + async) → resource tests → wire into client → commit.

**For each task:**
1. Read the endpoint data from `birdeye_api_endpoints.json` for that group
2. Create `src/birdeye/models/<category>.py` with request/response models
3. Create `tests/models/test_<category>.py` with serialization tests
4. Create `src/birdeye/resources/<category>.py` with sync + async resource classes
5. Create `tests/resources/test_<category>.py` with mocked transport tests
6. Add resource attributes to `BirdEye` and `AsyncBirdEye` in `client.py`
7. Run `uv run pytest tests/ -v` — all must pass
8. Commit: `git commit -m "feat: add <Category> resource with N endpoints"`

### Task 10: Custom Fields (7 endpoints)

**Files:**
- Create: `src/birdeye/models/custom_fields.py`
- Create: `src/birdeye/resources/custom_fields.py`
- Create: `tests/models/test_custom_fields.py`
- Create: `tests/resources/test_custom_fields.py`
- Modify: `src/birdeye/client.py` — add `self.custom_fields`

**Endpoints from Blueprint:**
- `POST /v1/business/public/custom-fields/create` — Create
- `PUT /v1/business/public/custom-fields/update/{fieldId}` — Update
- `GET /v1/business/public/custom-fields/get/{fieldId}` — Get
- `POST /v1/business/public/custom-fields/getList` — List
- `DELETE /v1/business/public/custom-fields/delete/{fieldId}` — Delete
- `PUT /v1/business/public/custom-fields/associate` — Associate
- `POST /v1/business/public/card` — Create custom card

Follow Task 9 pattern exactly.

---

### Task 11: User (5 endpoints)

**Files:**
- Create: `src/birdeye/models/user.py`
- Create: `src/birdeye/resources/user.py`
- Create: `tests/models/test_user.py`
- Create: `tests/resources/test_user.py`
- Modify: `src/birdeye/client.py` — add `self.user`

**Endpoints:**
- `POST /v1/user/signup/v2` — Create user
- `PUT /v1/user/updateUser` — Update user
- `DELETE /v1/user/remove` — Delete user
- `POST /v1/user/forgotpassword` — Forgot password
- `GET /v1/user/details` — Get user details

---

### Task 12: Reviews (9 endpoints)

**Files:**
- Create: `src/birdeye/models/reviews.py`
- Create: `src/birdeye/resources/reviews.py`
- Create: `tests/models/test_reviews.py`
- Create: `tests/resources/test_reviews.py`
- Modify: `src/birdeye/client.py` — add `self.reviews`

**Endpoints:**
- `POST /v1/review/businessId/{businessId}` — Get reviews (paginated)
- `GET /v1/review/businessid/{businessId}/summary` — Get review summary
- `PUT /v1/review/reply/business/{businessNumber}/review/{reviewId}` — Reply to review
- `POST /v1/tag` — Create tags
- `DELETE /v1/tag/{tagname}` — Delete tag
- `GET /v1/tag/all` — Get all tags
- `POST /v1/tag/add/review` — Assign tags to reviews
- `POST /v1/tag/remove/review` — Remove tags from reviews
- `POST /v1/tag/remove/all/review` — Remove all tags

Note: Reviews GET endpoint supports pagination with `sindex`/`count`.

---

### Task 13: Contact (11 endpoints)

**Files:**
- Create: `src/birdeye/models/contact.py`
- Create: `src/birdeye/resources/contact.py`
- Create: `tests/models/test_contact.py`
- Create: `tests/resources/test_contact.py`
- Modify: `src/birdeye/client.py` — add `self.contact`

**Endpoints:**
- `POST /v1/customer-v2/external/saveCustomer` — Create/update contact
- `POST /v1/customer-v2/external/getCustomer` — Get contact
- `POST /v1/customer-v2/external/deleteCustomer` — Delete contact
- `POST /v1/customer/checkin` — Customer checkin
- `GET /v1/customer/history/{customerId}` — Activity log
- `DELETE /v1/customer/id/{customerId}` — Delete customer
- `POST /v1/customer-v2/change-permission` — Subscribe/unsubscribe
- `POST /v2/customer/list` — Contacts list (paginated)
- `POST /v1/contact/details` — Customer/lead list
- `POST /v1/contactUs/{businessId}` — Contact us request
- `POST /v1/contact/{businessId}/update-feed` — Opt-out contact data

---

### Task 14: Contact V2 (5 endpoints)

**Files:**
- Create: `src/birdeye/resources/contact_v2.py`
- Create: `tests/resources/test_contact_v2.py`
- Modify: `src/birdeye/client.py` — add `self.contact_v2`

**Endpoints:**
- `POST /v1/contact/external/preferences/saveCustomer` — Upsert
- `POST /v1/contact/external/preferences/getCustomer` — Retrieve
- `POST /v1/contact/external/preferences/checkin` — Checkin
- `POST /v1/contact/external/preferences/change-permission` — Update preferences
- `POST /v1/contact/external/preferences/update-feed` — Get opted-out contacts

Note: Reuses models from `models/contact.py`.

---

### Task 15: Campaign (2 endpoints)

**Files:**
- Create: `src/birdeye/models/campaign.py`
- Create: `src/birdeye/resources/campaign.py`
- Create: `tests/models/test_campaign.py`
- Create: `tests/resources/test_campaign.py`
- Modify: `src/birdeye/client.py` — add `self.campaign`

**Endpoints:**
- `POST /v1/campaign/external/campaign-request-url` — Fetch request URL
- `POST /v1/campaign/external/default-review-sources` — Set default review sources

---

### Task 16: Aggregation (4 endpoints)

**Files:**
- Create: `src/birdeye/models/aggregation.py`
- Create: `src/birdeye/resources/aggregation.py`
- Create: `tests/models/test_aggregation.py`
- Create: `tests/resources/test_aggregation.py`
- Modify: `src/birdeye/client.py` — add `self.aggregation`

**Endpoints:**
- `GET /v1/aggregation/business/{businessId}` — Get all sources
- `GET /v1/survey/reviewsites-alias` — Get source list lite
- `POST /v1/aggregation/business/{business_id}` — Add URL
- `DELETE /v1/aggregation/business/{businessID}/aggregation/{aggregationID}` — Delete URL

---

### Task 17: Report (17 endpoints)

**Files:**
- Create: `src/birdeye/models/report.py`
- Create: `src/birdeye/resources/report.py`
- Create: `tests/models/test_report.py`
- Create: `tests/resources/test_report.py`
- Modify: `src/birdeye/client.py` — add `self.report`

**Endpoints:**
- `GET /v1/reports/smb` — Dashboard data
- `GET /v1/reports/business/analytics/email` — Review conversion report
- `POST /v1/reports/review/analytic/time` — Review and rating over time
- `POST /v1/reports/rating/location` — Reviews by location
- `POST /v1/review/report/count-by-rating/{BusinessId}` — Review count & rating
- `POST /v1/review/report/count-by-rating/employee/{BusinessId}` — By employee
- `POST /v1/keywords/opmetric/location` — Insights category by location
- `POST /v2/competitive/ranking` — Competitive ranking
- `POST /v1/reports/nps/time/elst` — NPS over time
- `POST /v1/reports/nps/location/elst` — NPS by location
- `POST /v1/reports/count/reviewsite` — Review by source
- `POST /v1/reports/count/visitors` — Visitor report
- `POST /v1/reports/usage` — Usage report
- `POST /v1/review/report/response-rate/time/rate-over-time` — Response rate over time
- `POST /v1/review/report/response-rate/by-location/overview` — Response rate by location
- `POST /v1/review/report/avg-response-time/by-location` — Avg response time by location
- `POST /v1/review/report/avg-response-time/time` — Avg response time over time

---

### Task 18: Survey (6 endpoints)

**Files:**
- Create: `src/birdeye/models/survey.py`
- Create: `src/birdeye/resources/survey.py`
- Create: `tests/models/test_survey.py`
- Create: `tests/resources/test_survey.py`
- Modify: `src/birdeye/client.py` — add `self.survey`

**Endpoints:**
- `GET /v1/survey/{survey_id}` — Get survey
- `POST /v1/survey/{survey_id}/submit` — Submit response
- `POST /v1/survey/ext/list/responses/{survey_id}` — List responses (paginated)
- `GET /v1/survey/business/{business_id}/all` — Get all surveys
- `POST /v1/survey/external/create/{businessId}` — Create survey
- `POST /v1/survey/{surveyId}/settings/update` — Update settings

---

### Task 19: Media (4 endpoints)

**Files:**
- Create: `src/birdeye/models/media.py`
- Create: `src/birdeye/resources/media.py`
- Create: `tests/models/test_media.py`
- Create: `tests/resources/test_media.py`
- Modify: `src/birdeye/client.py` — add `self.media`

**Endpoints:**
- `POST /v1/business/{businessNumber}/upload/media` — Upload
- `GET /v1/business/{businessNumber}/media/get` — Get
- `PUT /v1/business/{businessNumber}/update/media/{mediaId}` — Update
- `DELETE /v1/business/{businessNumber}/media/delete` — Delete

---

### Task 20: Social (6 endpoints)

**Files:**
- Create: `src/birdeye/models/social.py`
- Create: `src/birdeye/resources/social.py`
- Create: `tests/models/test_social.py`
- Create: `tests/resources/test_social.py`
- Modify: `src/birdeye/client.py` — add `self.social`

**Endpoints:**
- `POST /v1/social/{accountNumber}/schedule` — Schedule post
- `POST /v1/social/post/public/scheduled/edit/{accountNumber}` — Edit scheduled
- `POST /v1/social/post/public/published/edit/{accountNumber}` — Edit published
- `POST /v1/social/post/public/delete/{accountNumber}` — Delete post
- `GET /v1/social/{accountNumber}/post/track/{trackingId}` — Track post
- `POST /v1/social/open-url/performance/report` — Performance report

---

### Task 21: Employee (1 endpoint)

**Files:**
- Create: `src/birdeye/models/employee.py`
- Create: `src/birdeye/resources/employee.py`
- Create: `tests/models/test_employee.py`
- Create: `tests/resources/test_employee.py`
- Modify: `src/birdeye/client.py` — add `self.employee`

**Endpoint:**
- `GET /v1/employee/{businessId}` — Get employees

---

### Task 22: Conversation (1 endpoint)

**Files:**
- Create: `src/birdeye/models/conversation.py`
- Create: `src/birdeye/resources/conversation.py`
- Create: `tests/models/test_conversation.py`
- Create: `tests/resources/test_conversation.py`
- Modify: `src/birdeye/client.py` — add `self.conversation`

**Endpoint:**
- `POST /v1/messenger/export` — List conversations

---

### Task 23: Subscription (2 endpoints)

**Files:**
- Create: `src/birdeye/models/subscription.py`
- Create: `src/birdeye/resources/subscription.py`
- Create: `tests/models/test_subscription.py`
- Create: `tests/resources/test_subscription.py`
- Modify: `src/birdeye/client.py` — add `self.subscription`

**Endpoints:**
- `POST /v1/subscriptions/subscribe` — Create subscription
- `GET /v1/subscriptions/unsubscribe/{subscriptionId}` — Unsubscribe

---

### Task 24: Webhook (2 endpoints)

**Files:**
- Create: `src/birdeye/models/webhook.py`
- Create: `src/birdeye/resources/webhook.py`
- Create: `tests/models/test_webhook.py`
- Create: `tests/resources/test_webhook.py`
- Modify: `src/birdeye/client.py` — add `self.webhook`

**Endpoints:**
- `GET /v1/messenger/webhook/event` — List webhook events
- `POST /v1/messenger/subscribe/webhook/event` — Create subscription

---

### Task 25: Competitor (10 endpoints)

**Files:**
- Create: `src/birdeye/models/competitor.py`
- Create: `src/birdeye/resources/competitor.py`
- Create: `tests/models/test_competitor.py`
- Create: `tests/resources/test_competitor.py`
- Modify: `src/birdeye/client.py` — add `self.competitor`

**Endpoints:**
- `GET /v1/business/{EnterpriseBusinessNumber}/child?isCompetitor` — Get competitor business
- `GET /v1/business/{id}/child?isCompetitor` — Get competitor child business
- `GET /v1/business/{businessId}/competitors` — Get business competitors
- `POST /v1/signup/competitor/{businessNumber}` — Create competitor enterprise
- `POST /v1/signup/competitor/{businessId}` — Create child in competitor enterprise
- `POST /v1/aggregation/competitor/{compAccountId}/{businessNumber}` — Add competitor aggregation
- `POST /v1/review/businessId/{id}?isCompetitor` — Get competitor reviews
- `POST /v1/competitors/competitive-insight/categories/{businessNumber}` — Category scores
- `POST /v1/competitors/competitive-insight/themes/{businessNumber}` — Theme stats
- `POST /v1/competitors/competitive-insight/keywords/{businessNumber}` — Keyword stats

---

### Task 26: Competitor AI (2 endpoints)

**Files:**
- Create: `src/birdeye/models/competitor_ai.py`
- Create: `src/birdeye/resources/competitor_ai.py`
- Create: `tests/models/test_competitor_ai.py`
- Create: `tests/resources/test_competitor_ai.py`
- Modify: `src/birdeye/client.py` — add `self.competitor_ai`

**Endpoints:**
- `POST /v1/competitors/review` — Retrieve competitor reviews
- `POST /v1/competitors/review/metrics` — Retrieve competitor review metrics

---

### Task 27: Insight AI (2 endpoints)

**Files:**
- Create: `src/birdeye/models/insight_ai.py`
- Create: `src/birdeye/resources/insight_ai.py`
- Create: `tests/models/test_insight_ai.py`
- Create: `tests/resources/test_insight_ai.py`
- Modify: `src/birdeye/client.py` — add `self.insight_ai`

**Endpoints:**
- `POST /v1/insight/experience/scoreBenchmark` — Experience score benchmark
- `POST /v1/insight/experience/locationInfo` — Experience location info

---

### Task 28: Google Q&A (9 endpoints)

**Files:**
- Create: `src/birdeye/models/google_qna.py`
- Create: `src/birdeye/resources/google_qna.py`
- Create: `tests/models/test_google_qna.py`
- Create: `tests/resources/test_google_qna.py`
- Modify: `src/birdeye/client.py` — add `self.google_qna`

**Endpoints:**
- `POST /v1/qna/question/create` — Create question
- `POST /v1/qna/answer/create` — Create answer
- `PUT /v1/qna/question/update` — Update question
- `PUT /v1/qna/answer/update` — Update answer
- `POST /v1/qna/question/delete` — Delete question
- `POST /v1/qna/answer/delete` — Delete answer
- `DELETE /v1/qna/question/deleteAll` — Delete all Q&A
- `POST /v1/qna/get` — Get all Q&A
- `POST /v1/qna/unanswered/get` — Get unanswered Q&A

---

### Task 29: Google Services (6 endpoints)

**Files:**
- Create: `src/birdeye/models/google_services.py`
- Create: `src/birdeye/resources/google_services.py`
- Create: `tests/models/test_google_services.py`
- Create: `tests/resources/test_google_services.py`
- Modify: `src/birdeye/client.py` — add `self.google_services`

**Endpoints:**
- `POST /v1/google-services/service/create` — Create service
- `POST /v1/google-services/services` — Get all services
- `POST /v1/google-services/service/update` — Update service
- `POST /v1/google-services/service/delete` — Delete services
- `GET /v1/google-services/service/location-mapping` — Get location mapping
- `POST /v1/google-services/services/location-mapping` — Update location mapping

---

### Task 30: FAQ (1 endpoint)

**Files:**
- Create: `src/birdeye/models/faq.py`
- Create: `src/birdeye/resources/faq.py`
- Create: `tests/models/test_faq.py`
- Create: `tests/resources/test_faq.py`
- Modify: `src/birdeye/client.py` — add `self.faq`

**Endpoint:**
- `POST /v1/quero/external/get-all-qna` — Get all QnA

---

### Task 31: Listing (15 endpoints)

**Files:**
- Create: `src/birdeye/models/listing.py`
- Create: `src/birdeye/resources/listing.py`
- Create: `tests/models/test_listing.py`
- Create: `tests/resources/test_listing.py`
- Modify: `src/birdeye/client.py` — add `self.listing`

**Endpoints:**
- `POST /v1/listing/fix` — Fix listing
- `GET /v1/listing/status/location` — Location status report
- `POST /v1/listing/insights` — Listing insights
- `POST /v1/listing/report/{reportType}/datapoints` — Insights datapoints
- `GET /v1/listing/{businessNumber}/gmb-attributes-list` — GMB attributes
- `GET /v1/listing/{businessNumber}/apple-location-attributes-list` — Apple attributes
- `GET /v1/listing/{businessNumber}/apple-action-links` — Apple action links
- `GET /v1/listing/{businessNumber}/category-list` — Category list
- `POST /v1/listing/{businessNumber}/create` — Create listing
- `PUT /v1/listing/{businessNumber}/update` — Update listing
- `GET /v1/listing/{businessNumber}/get` — Get listing
- `GET /v1/listing/{businessNumber}/more-hours-type` — More hours type
- `POST /v1/listing/{businessNumber}/gmb/keywords` — Google keywords count
- `POST /v1/listing/{businessNumber}/deactivate` — Deactivate listing
- `POST /v1/listing/menu-details` — Retrieve menu details

---

### Task 32: GMB Products (8 endpoints)

**Files:**
- Create: `src/birdeye/models/gmb_products.py`
- Create: `src/birdeye/resources/gmb_products.py`
- Create: `tests/models/test_gmb_products.py`
- Create: `tests/resources/test_gmb_products.py`
- Modify: `src/birdeye/client.py` — add `self.gmb_products`

**Endpoints:**
- `POST /v1/listing/public/product/setup/googleMerchant` — Onboard merchant
- `POST /v1/listing/public/product` — Create product
- `PUT /v1/listing/public/product/{productId}` — Update product
- `GET /v1/listing/public/product/{productIdentifier}` — Get product
- `POST /v1/listing/public/product/deleteProduct` — Delete products
- `POST /v1/listing/public/product/getList` — List products
- `POST /v1/listing/public/product/addProduct` — Add products to location
- `POST /v1/listing/public/product/removeProduct` — Remove products from location

---

### Task 33: Ticketing (4 endpoints)

**Files:**
- Create: `src/birdeye/models/ticketing.py`
- Create: `src/birdeye/resources/ticketing.py`
- Create: `tests/models/test_ticketing.py`
- Create: `tests/resources/test_ticketing.py`
- Modify: `src/birdeye/client.py` — add `self.ticketing`

**Endpoints:**
- `PUT /v1/ticket/{businessNumber}/create-ticket` — Create ticket
- `POST /v1/ticket/{businessNumber}/comment-activity` — Add comments
- `PUT /v1/ticket/{businessNumber}/update` — Update ticket
- `POST /v1/ticket/{businessNumber}/get/all` — Get all tickets

---

### Task 34: Integration (1 endpoint)

**Files:**
- Create: `src/birdeye/models/integration.py`
- Create: `src/birdeye/resources/integration.py`
- Create: `tests/models/test_integration.py`
- Create: `tests/resources/test_integration.py`
- Modify: `src/birdeye/client.py` — add `self.integration`

**Endpoint:**
- `PUT /v1/integrations/add/businessintegrationmapping` — Add mapping

---

## Phase 4: Finalization

### Task 35: Final client wiring and public API

**Files:**
- Modify: `src/birdeye/client.py` — verify all 26 resources are wired
- Modify: `src/birdeye/__init__.py` — export all public models and types

- [ ] **Step 1: Verify all resources are wired in client.py**

Check that `BirdEye` and `AsyncBirdEye` both have attributes for all 26 resource categories:
`business`, `custom_fields`, `user`, `reviews`, `contact`, `contact_v2`, `campaign`, `aggregation`, `report`, `survey`, `media`, `social`, `employee`, `conversation`, `subscription`, `webhook`, `competitor`, `competitor_ai`, `insight_ai`, `google_qna`, `google_services`, `faq`, `listing`, `gmb_products`, `ticketing`, `integration`

- [ ] **Step 2: Update `__init__.py` exports**

Export the two clients, all exception types, key model types, and SortOrder enum.

- [ ] **Step 3: Run full test suite**

```bash
uv run pytest tests/ -v --tb=short
```

Expected: All tests pass

- [ ] **Step 4: Run type checker**

```bash
uv run pyright src/
```

Expected: 0 errors

- [ ] **Step 5: Run linter**

```bash
uv run ruff check src/ tests/
uv run ruff format --check src/ tests/
```

Expected: No issues

- [ ] **Step 6: Commit**

```bash
git add -A
git commit -m "feat: complete birdeye-py client with all 26 resource categories"
```

---

### Task 36: Lint, type-check, and fix any issues

- [ ] **Step 1: Fix any pyright errors**

```bash
uv run pyright src/
```

Fix all strict-mode type errors.

- [ ] **Step 2: Fix any ruff issues**

```bash
uv run ruff check src/ tests/ --fix
uv run ruff format src/ tests/
```

- [ ] **Step 3: Run full test suite with coverage**

```bash
uv run pytest tests/ -v --cov=birdeye --cov-report=term-missing
```

Target: 90%+ coverage

- [ ] **Step 4: Commit fixes**

```bash
git add -A
git commit -m "chore: fix lint and type errors, verify coverage"
```
