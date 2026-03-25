# Contributing to birdeye-py

Thank you for your interest in contributing. This guide covers everything you need to get started.

## Prerequisites

- Python 3.10 or higher
- [uv](https://docs.astral.sh/uv/) for dependency management and running tools

## Setting Up the Development Environment

```bash
git clone https://github.com/your-org/birdeye.py.git
cd birdeye.py
uv sync --all-extras
```

This installs the package in editable mode along with all development dependencies (pytest, ruff, pyright, etc.).

## Running Tests

```bash
uv run pytest tests/ -v
```

To run a specific test file:

```bash
uv run pytest tests/resources/test_business.py -v
```

To run with coverage:

```bash
uv run pytest tests/ -v --cov=src/birdeye
```

## Linting and Formatting

Check for lint errors:

```bash
uv run ruff check src/ tests/
```

Auto-fix lint errors:

```bash
uv run ruff check --fix src/ tests/
```

Format code:

```bash
uv run ruff format src/ tests/
```

## Type Checking

```bash
uv run pyright src/
```

All type checks must pass before a PR will be merged. The project uses strict mode.

## Code Style

- Follow the patterns established in existing resource and model files.
- All method parameters must be keyword-only (use `*` in the signature).
- Use Pydantic models (subclassing `BirdEyeModel`) for all request and response bodies.
- Model fields use `snake_case`; the base model auto-generates `camelCase` aliases for serialization.
- Keep resource classes thin: validate inputs with Pydantic, delegate HTTP to `self._get` / `self._post` / `self._put` / `self._delete`, and return validated model instances.
- Mirror every sync resource class with an async counterpart in the same file.
- Line length limit is 130 characters.

## Adding a New Resource

Follow these steps to add a new API resource end-to-end.

### 1. Create the models

Add a new file at `src/birdeye/models/<resource>.py`. Subclass `BirdEyeModel` for every request body and response shape:

```python
# src/birdeye/models/widget.py
from birdeye.models._base import BirdEyeModel


class Widget(BirdEyeModel):
    widget_id: str | None = None
    name: str | None = None


class CreateWidgetRequest(BirdEyeModel):
    name: str
    type: str
```

### 2. Create the resource

Add `src/birdeye/resources/<resource>.py` with a `SyncResource` subclass and a matching `AsyncResource` subclass:

```python
# src/birdeye/resources/widget.py
from birdeye.models.widget import Widget, CreateWidgetRequest
from birdeye.resources._base import AsyncResource, SyncResource


class WidgetResource(SyncResource):
    def get(self, *, widget_id: str) -> Widget:
        return Widget.model_validate(self._get(f"/v1/widget/{widget_id}"))

    def create(self, *, business_id: str, data: CreateWidgetRequest) -> Widget:
        return Widget.model_validate(
            self._post("/v1/widget", params={"businessId": business_id},
                       json=data.model_dump(by_alias=True, exclude_none=True))
        )


class AsyncWidgetResource(AsyncResource):
    async def get(self, *, widget_id: str) -> Widget:
        return Widget.model_validate(await self._get(f"/v1/widget/{widget_id}"))

    async def create(self, *, business_id: str, data: CreateWidgetRequest) -> Widget:
        return Widget.model_validate(
            await self._post("/v1/widget", params={"businessId": business_id},
                             json=data.model_dump(by_alias=True, exclude_none=True))
        )
```

### 3. Wire into the client

Import both resource classes in `src/birdeye/client.py` and add them to `BirdEye.__init__` and `AsyncBirdEye.__init__`:

```python
from birdeye.resources.widget import AsyncWidgetResource, WidgetResource

class BirdEye:
    def __init__(self, ...) -> None:
        ...
        self.widget = WidgetResource(self._transport)

class AsyncBirdEye:
    def __init__(self, ...) -> None:
        ...
        self.widget = AsyncWidgetResource(self._transport)
```

### 4. Add tests

Create `tests/resources/test_widget.py`. Use `respx` to mock HTTP calls. Mirror the pattern in existing test files: one class for sync, one for async, a helper function per transport.

```python
import respx
from birdeye._transport import SyncTransport
from birdeye.models.widget import Widget
from birdeye.resources.widget import WidgetResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestWidgetResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/widget/abc").respond(200, json={"widgetId": "abc"})
        result = WidgetResource(_sync_transport()).get(widget_id="abc")
        assert isinstance(result, Widget)
```

## Pull Request Guidelines

- **One feature or fix per PR.** Keep scope small and focused.
- **Tests are required.** Every new endpoint needs at least one sync test and one async test.
- **Type checks must pass.** Run `uv run pyright src/` locally before opening the PR.
- **Lint must be clean.** Run `uv run ruff check src/ tests/` and resolve any issues.
- Write a clear PR description explaining what the change does and why.
- Reference any related issues in the PR description.
