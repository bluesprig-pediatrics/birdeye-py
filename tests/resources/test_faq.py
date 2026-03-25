import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.faq import FAQGetAllRequest
from birdeye.resources.faq import AsyncFAQResource, FAQResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestFAQResourceSync:
    @respx.mock
    def test_get_all_qna(self):
        respx.post(f"{BASE_URL}/v1/quero/external/get-all-qna").respond(200, json={"qna": []})
        resource = FAQResource(_sync_transport())
        data = FAQGetAllRequest(business_numbers=[123456, 789012])
        result = resource.get_all_qna(data=data)
        assert result is not None

    @respx.mock
    def test_get_all_qna_with_params(self):
        respx.post(f"{BASE_URL}/v1/quero/external/get-all-qna").respond(200, json={"qna": []})
        resource = FAQResource(_sync_transport())
        data = FAQGetAllRequest(business_numbers=[123456])
        result = resource.get_all_qna(data=data, s_index=0, count=25, order="desc")
        assert result is not None


class TestFAQResourceAsync:
    @respx.mock
    async def test_get_all_qna(self):
        respx.post(f"{BASE_URL}/v1/quero/external/get-all-qna").respond(200, json={"qna": []})
        resource = AsyncFAQResource(_async_transport())
        data = FAQGetAllRequest(business_numbers=[111222])
        result = await resource.get_all_qna(data=data)
        assert result is not None

    @respx.mock
    async def test_get_all_qna_with_params(self):
        respx.post(f"{BASE_URL}/v1/quero/external/get-all-qna").respond(200, json={"qna": []})
        resource = AsyncFAQResource(_async_transport())
        data = FAQGetAllRequest(business_numbers=[111222])
        result = await resource.get_all_qna(data=data, s_index=0, count=10, order="asc")
        assert result is not None
