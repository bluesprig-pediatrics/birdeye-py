# BirdEye Python API Client — Design Spec

## Overview

A full-coverage, typed Python REST API client for the [BirdEye](https://birdeye.com) reputation management platform. Wraps all 153 endpoints across 26 API categories with Pydantic models for requests and responses, sync and async support, and automatic pagination.

**Package name:** `birdeye-py` (import as `birdeye`)
**Python:** 3.10+
**Tooling:** uv, ruff, pyright, pytest
**HTTP library:** httpx (sync + async)

## API Surface

Base URL: `https://api.birdeye.com/resources`
Authentication: `x-api-key` header
Rate limiting: per API key, HTTP 429 with `Retry-After`
Pagination: `sindex` + `count`, max window 100,000

### Endpoint Categories (26 groups, 153 endpoints)

| Category | Endpoints | Key Operations |
|----------|-----------|----------------|
| Business | 13 | CRUD, search, status, hierarchy, impressions |
| Custom Fields | 7 | CRUD, list, associate |
| User | 5 | CRUD, forgot password |
| Reviews | 9 | Get, summary, reply, tag management |
| Contact | 11 | CRUD, checkin, subscribe, activity log |
| Contact V2 | 5 | Upsert, retrieve, checkin, preferences |
| Campaign | 2 | Request URL, default review sources |
| Aggregation | 4 | Get/add/delete sources |
| Report | 17 | Dashboard, analytics, NPS, competitive, usage |
| Survey | 6 | CRUD, responses, settings |
| Media | 4 | Upload, get, update, delete |
| Social | 6 | Schedule, edit, delete, track posts |
| Employee | 1 | Get employees |
| Conversation | 1 | List conversations |
| Subscription | 2 | Subscribe, unsubscribe |
| Webhook | 2 | List events, create subscription |
| Competitor | 10 | CRUD, reviews, insights |
| Competitor AI | 2 | Reviews, metrics |
| Insight AI | 2 | Score benchmark, location info |
| Google Q&A | 9 | CRUD questions/answers |
| Google Services | 6 | CRUD services, location mapping |
| FAQ | 1 | Get all Q&A |
| Listing | 15 | CRUD, insights, attributes, categories, keywords |
| GMB Products | 8 | CRUD products, location mapping |
| Ticketing | 4 | CRUD tickets, comments |
| Integration | 1 | Add business integration mapping |

## Architecture

### Project Structure

```
birdeye-py/
  pyproject.toml
  src/
    birdeye/
      __init__.py              # Public API: BirdEye, AsyncBirdEye
      client.py                # BirdEye (sync) + AsyncBirdEye (async)
      _base_client.py          # Shared auth, headers, base URL, config
      _transport.py            # SyncTransport + AsyncTransport (httpx)
      _exceptions.py           # BirdEyeError hierarchy
      _pagination.py           # PaginatedResponse, PageIterator
      _types.py                # Shared type aliases, enums
      py.typed                 # PEP 561 marker
      resources/
        __init__.py
        _base.py               # BaseResource
        business.py            # 13 methods
        custom_fields.py       # 7 methods
        user.py                # 5 methods
        reviews.py             # 9 methods
        contact.py             # 11 methods
        contact_v2.py          # 5 methods
        campaign.py            # 2 methods
        aggregation.py         # 4 methods
        report.py              # 17 methods
        survey.py              # 6 methods
        media.py               # 4 methods
        social.py              # 6 methods
        employee.py            # 1 method
        conversation.py        # 1 method
        subscription.py        # 2 methods
        webhook.py             # 2 methods
        competitor.py          # 10 methods
        competitor_ai.py       # 2 methods
        insight_ai.py          # 2 methods
        google_qna.py          # 9 methods
        google_services.py     # 6 methods
        faq.py                 # 1 method
        listing.py             # 15 methods
        gmb_products.py        # 8 methods
        ticketing.py           # 4 methods
        integration.py         # 1 method
      models/
        __init__.py
        _base.py               # BirdEyeModel base config
        business.py
        custom_fields.py
        user.py
        reviews.py
        contact.py
        campaign.py
        aggregation.py
        report.py
        survey.py
        media.py
        social.py
        employee.py
        conversation.py
        subscription.py
        webhook.py
        competitor.py
        insight_ai.py
        competitor_ai.py
        google_qna.py
        google_services.py
        faq.py
        listing.py
        gmb_products.py
        ticketing.py
        integration.py
  tests/
    conftest.py
    fixtures/                  # JSON response fixtures
    test_client.py
    test_transport.py
    test_pagination.py
    resources/                 # One test file per resource
    models/                    # Model serialization tests
```

### Client & Transport Layer

Two client classes with identical interfaces:

```python
from birdeye import BirdEye, AsyncBirdEye

# Sync
client = BirdEye(api_key="sk-...")
business = client.business.get(business_id="123")

# Async
async_client = AsyncBirdEye(api_key="sk-...")
business = await async_client.business.get(business_id="123")

# Context manager support
with BirdEye(api_key="sk-...") as client:
    ...

async with AsyncBirdEye(api_key="sk-...") as client:
    ...
```

**BaseClient configuration:**
- `api_key: str` — required, sent as `x-api-key` header
- `base_url: str` — defaults to `https://api.birdeye.com/resources`
- `timeout: float` — defaults to 30.0 seconds
- `max_retries: int` — defaults to 2, exponential backoff on 429/5xx
- `default_headers: dict[str, str]` — merged into every request

**Transport layer:**
- `SyncTransport` wraps `httpx.Client`
- `AsyncTransport` wraps `httpx.AsyncClient`
- Both implement `request(method, path, params, json, headers) -> dict`
- Retry logic with exponential backoff, reads `Retry-After` on 429
- `BirdEye` creates `SyncTransport`, `AsyncBirdEye` creates `AsyncTransport`
- Resources receive the transport and are agnostic to sync/async

**Error hierarchy:**

```
BirdEyeError
  ├── AuthenticationError      # Invalid API key (code 88)
  ├── RateLimitError           # 429 (code 89), exposes retry_after
  ├── NotFoundError            # 404
  ├── ValidationError          # 400
  └── APIError                 # Everything else, exposes code + message
```

All exceptions carry `status_code`, `error_code`, and `message`.

### Resource Pattern

Each API category is a resource class with typed methods:

```python
class BusinessResource:
    def __init__(self, transport: Transport) -> None:
        self._transport = transport

    def get(self, *, business_id: str) -> Business:
        response = self._transport.request("GET", f"/v1/business/{business_id}")
        return Business.model_validate(response)

    def search(
        self,
        *,
        business_number: str,
        search_str: str,
        page_size: int = 10,
        start_index: int = 0,
        sort_by: str | None = None,
        sort_order: SortOrder | None = None,
    ) -> BusinessSearchResult:
        ...
```

Conventions:
- All parameters are keyword-only
- Path parameters are explicit method args
- Query parameters are method args with defaults
- Complex request bodies accept Pydantic model: `client.business.create(data=CreateBusinessRequest(...))`
- Return types are always Pydantic models

### Pagination

BirdEye uses `sindex` + `count` with a max window of 100,000.

```python
# Manual
page = client.reviews.get(business_id="123", start_index=0, count=20)

# Auto-pagination
for review in client.reviews.get(business_id="123").auto_paginate():
    print(review.text)

# Async
async for review in (await async_client.reviews.get(...)).auto_paginate():
    print(review.text)
```

Implementation:
- Paginated endpoints return `PaginatedResponse[T]` with `items`, `total_count`, `start_index`, `count`
- `auto_paginate()` returns `PageIterator[T]` (sync) or `AsyncPageIterator[T]`
- Iterator holds transport reference + original params, fetches pages lazily
- Stops at 100,000 window ceiling

### Pydantic Models

Base configuration:

```python
from pydantic import BaseModel, ConfigDict

class BirdEyeModel(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        alias_generator=to_camel,
        extra="allow",
    )
```

- `alias_generator=to_camel` — snake_case Python ↔ camelCase API
- `extra="allow"` — forward-compatible with new API fields
- `populate_by_name=True` — construct with either naming convention

Naming:
- `Create{Resource}Request`, `Update{Resource}Request` for request bodies
- `{Resource}` for primary response entities
- `{Resource}List` or `{Resource}SearchResult` for collections
- Enums for fixed values: `SortOrder`, `BusinessStatus`, `ReviewStatus`

Schema gaps:
- The API Blueprint has sample payloads, not full schemas
- Model all fields from samples with correct types
- Liberal use of `| None = None` for potentially omitted fields
- `extra="allow"` catches undocumented fields
- Iterate as real responses reveal additional fields

## Testing Strategy

**Tier 1 — Unit: models and serialization**
- Pydantic serialize/deserialize (snake ↔ camel)
- `extra="allow"` passthrough
- Input validation

**Tier 2 — Unit: resource methods with mocked transport**
- Mock transport returns pre-canned JSON
- Verify correct request construction (method, path, params, body)
- Verify response deserialization into correct model
- Verify error responses raise correct exception
- Covers all 153 endpoints

**Tier 3 — Integration: optional, real API**
- Gated behind `--run-integration` flag + `BIRDEYE_API_KEY` env var
- Read-only endpoints only (get business, get reviews)
- Skipped in CI by default
- Never creates/mutates/deletes real data

**Tooling:**
- pytest, pytest-asyncio, respx (httpx mocking)
- Coverage target: 90%+ on resources and models

## Dependencies

**Runtime:**
- `httpx>=0.27` — sync + async HTTP
- `pydantic>=2.0` — models and validation

**Dev:**
- `pytest`, `pytest-asyncio`, `respx` — testing
- `ruff` — linting + formatting
- `pyright` — type checking

## Open Questions

None — all decisions resolved during brainstorming. The API Blueprint sample payloads will serve as the basis for initial model definitions, with refinement as real API responses are observed.
