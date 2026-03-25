import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.competitor_ai import (
    CompetitorAIReviewMetricsRequest,
    CompetitorAIReviewRequest,
)
from birdeye.resources.competitor_ai import (
    AsyncCompetitorAIResource,
    CompetitorAIResource,
)

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestCompetitorAIResourceSync:
    @respx.mock
    def test_get_reviews(self):
        respx.post(f"{BASE_URL}/v1/competitors/review").respond(200, json={"reviews": []})
        resource = CompetitorAIResource(_sync_transport())
        data = CompetitorAIReviewRequest(from_date="04/01/2024", to_date="08/03/2025")
        result = resource.get_reviews(data=data)
        assert result is not None

    @respx.mock
    def test_get_metrics(self):
        respx.post(f"{BASE_URL}/v1/competitors/review/metrics").respond(200, json={"metrics": {}})
        resource = CompetitorAIResource(_sync_transport())
        data = CompetitorAIReviewMetricsRequest(from_date="04/01/2024", to_date="08/03/2025")
        result = resource.get_metrics(data=data)
        assert result is not None

    @respx.mock
    def test_get_metrics_with_pagination(self):
        respx.post(f"{BASE_URL}/v1/competitors/review/metrics").respond(200, json={"metrics": {}})
        resource = CompetitorAIResource(_sync_transport())
        data = CompetitorAIReviewMetricsRequest()
        result = resource.get_metrics(data=data, start_index=0, page_size=25, sort_order="desc")
        assert result is not None

    @respx.mock
    def test_get_reviews_with_pagination(self):
        respx.post(f"{BASE_URL}/v1/competitors/review").respond(200, json={"reviews": []})
        resource = CompetitorAIResource(_sync_transport())
        data = CompetitorAIReviewRequest()
        result = resource.get_reviews(data=data, start_index=0, page_size=25, sort_order="desc")
        assert result is not None


class TestCompetitorAIResourceAsync:
    @respx.mock
    async def test_get_reviews(self):
        respx.post(f"{BASE_URL}/v1/competitors/review").respond(200, json={"reviews": []})
        resource = AsyncCompetitorAIResource(_async_transport())
        data = CompetitorAIReviewRequest()
        result = await resource.get_reviews(data=data)
        assert result is not None

    @respx.mock
    async def test_get_reviews_with_all_params(self):
        respx.post(f"{BASE_URL}/v1/competitors/review").respond(200, json={"reviews": []})
        resource = AsyncCompetitorAIResource(_async_transport())
        data = CompetitorAIReviewRequest(from_date="01/01/2024", to_date="12/31/2024")
        result = await resource.get_reviews(data=data, start_index=5, page_size=10, sort_order="asc")
        assert result is not None

    @respx.mock
    async def test_get_metrics(self):
        respx.post(f"{BASE_URL}/v1/competitors/review/metrics").respond(200, json={"metrics": {}})
        resource = AsyncCompetitorAIResource(_async_transport())
        data = CompetitorAIReviewMetricsRequest(from_date="01/01/2024", to_date="12/31/2024")
        result = await resource.get_metrics(data=data)
        assert result is not None

    @respx.mock
    async def test_get_metrics_with_params(self):
        respx.post(f"{BASE_URL}/v1/competitors/review/metrics").respond(200, json={"metrics": {}})
        resource = AsyncCompetitorAIResource(_async_transport())
        data = CompetitorAIReviewMetricsRequest()
        result = await resource.get_metrics(data=data, start_index=0, page_size=25, sort_order="desc")
        assert result is not None
