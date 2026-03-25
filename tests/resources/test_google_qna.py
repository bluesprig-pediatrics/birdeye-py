import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.google_qna import (
    CreateAnswerRequest,
    CreateQuestionRequest,
    DeleteAnswerRequest,
    DeleteQuestionRequest,
    QnAListRequest,
)
from birdeye.resources.google_qna import AsyncGoogleQnAResource, GoogleQnAResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestGoogleQnAResourceSync:
    @respx.mock
    def test_create_question(self):
        respx.post(f"{BASE_URL}/v1/qna/question/create").respond(200, json={"questionId": 7812})
        resource = GoogleQnAResource(_sync_transport())
        data = CreateQuestionRequest(question="What are your hours?", answer="9-5 daily")
        result = resource.create_question(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_all(self):
        respx.post(f"{BASE_URL}/v1/qna/get").respond(200, json={"questions": [], "totalCount": 0})
        resource = GoogleQnAResource(_sync_transport())
        data = QnAListRequest(start_index=0, page_size=25)
        result = resource.get_all(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_unanswered(self):
        respx.post(f"{BASE_URL}/v1/qna/unanswered/get").respond(200, json={"questions": []})
        resource = GoogleQnAResource(_sync_transport())
        data = QnAListRequest(start_index=0, page_size=10)
        result = resource.get_unanswered(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_delete_question(self):
        respx.post(f"{BASE_URL}/v1/qna/question/delete").respond(200, json={"status": "ok"})
        resource = GoogleQnAResource(_sync_transport())
        data = DeleteQuestionRequest(question_id=7812)
        result = resource.delete_question(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_delete_all(self):
        respx.delete(f"{BASE_URL}/v1/qna/question/deleteAll").respond(200, json={})
        resource = GoogleQnAResource(_sync_transport())
        result = resource.delete_all(business_id="biz-1")
        assert result is not None


class TestGoogleQnAResourceAsync:
    @respx.mock
    async def test_get_all(self):
        respx.post(f"{BASE_URL}/v1/qna/get").respond(200, json={"questions": []})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = QnAListRequest(page_size=25)
        result = await resource.get_all(business_id="biz-2", data=data)
        assert result is not None
