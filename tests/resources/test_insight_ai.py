import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.insight_ai import InsightExperienceRequest
from birdeye.resources.insight_ai import AsyncInsightAIResource, InsightAIResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestInsightAIResourceSync:
    @respx.mock
    def test_score_benchmark(self):
        respx.post(f"{BASE_URL}/v1/insight/experience/scoreBenchmark").respond(200, json={"score": 4.5})
        resource = InsightAIResource(_sync_transport())
        data = InsightExperienceRequest(
            review_sources=["Google", "Facebook"],
            start_date="02/25/2025",
            end_date="02/01/2026",
        )
        result = resource.score_benchmark(data=data)
        assert result is not None

    @respx.mock
    def test_location_info(self):
        respx.post(f"{BASE_URL}/v1/insight/experience/locationInfo").respond(200, json={"locations": []})
        resource = InsightAIResource(_sync_transport())
        data = InsightExperienceRequest(business_numbers=[123, 456])
        result = resource.location_info(data=data)
        assert result is not None


class TestInsightAIResourceAsync:
    @respx.mock
    async def test_score_benchmark(self):
        respx.post(f"{BASE_URL}/v1/insight/experience/scoreBenchmark").respond(200, json={"score": 4.2})
        resource = AsyncInsightAIResource(_async_transport())
        data = InsightExperienceRequest()
        result = await resource.score_benchmark(data=data)
        assert result is not None

    @respx.mock
    async def test_location_info(self):
        respx.post(f"{BASE_URL}/v1/insight/experience/locationInfo").respond(200, json={"locations": []})
        resource = AsyncInsightAIResource(_async_transport())
        data = InsightExperienceRequest(business_numbers=[789])
        result = await resource.location_info(data=data)
        assert result is not None
