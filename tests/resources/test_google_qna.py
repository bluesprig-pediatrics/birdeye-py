import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.google_qna import (
    CreateAnswerRequest,
    CreateQuestionRequest,
    DeleteAnswerRequest,
    DeleteQuestionRequest,
    QnAListRequest,
    UpdateAnswerRequest,
    UpdateQuestionRequest,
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

    @respx.mock
    def test_create_answer(self):
        respx.post(f"{BASE_URL}/v1/qna/answer/create").respond(200, json={"answerId": 100})
        resource = GoogleQnAResource(_sync_transport())
        data = CreateAnswerRequest(question_id=7812, answer="Our hours are 9-5")
        result = resource.create_answer(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_update_question(self):
        respx.put(f"{BASE_URL}/v1/qna/question/update").respond(200, json={"questionId": 7812})
        resource = GoogleQnAResource(_sync_transport())
        data = UpdateQuestionRequest(question_id=7812, question="Updated question?")
        result = resource.update_question(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_update_answer(self):
        respx.put(f"{BASE_URL}/v1/qna/answer/update").respond(200, json={"answerId": 100})
        resource = GoogleQnAResource(_sync_transport())
        data = UpdateAnswerRequest(question_id=7812, answer_id=100, question="Updated")
        result = resource.update_answer(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_delete_answer(self):
        respx.post(f"{BASE_URL}/v1/qna/answer/delete").respond(200, json={"status": "ok"})
        resource = GoogleQnAResource(_sync_transport())
        data = DeleteAnswerRequest(question_id=7812, answer_id=100)
        result = resource.delete_answer(business_id="biz-1", data=data)
        assert result is not None


class TestGoogleQnAResourceAsync:
    @respx.mock
    async def test_get_all(self):
        respx.post(f"{BASE_URL}/v1/qna/get").respond(200, json={"questions": []})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = QnAListRequest(page_size=25)
        result = await resource.get_all(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_create_question(self):
        respx.post(f"{BASE_URL}/v1/qna/question/create").respond(200, json={"questionId": 8000})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = CreateQuestionRequest(question="Async question?", answer="Async answer")
        result = await resource.create_question(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_create_answer(self):
        respx.post(f"{BASE_URL}/v1/qna/answer/create").respond(200, json={"answerId": 200})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = CreateAnswerRequest(question_id=8000, answer="Async answer text")
        result = await resource.create_answer(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_update_question(self):
        respx.put(f"{BASE_URL}/v1/qna/question/update").respond(200, json={})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = UpdateQuestionRequest(question_id=8000, question="Updated async?")
        result = await resource.update_question(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_update_answer(self):
        respx.put(f"{BASE_URL}/v1/qna/answer/update").respond(200, json={})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = UpdateAnswerRequest(question_id=8000, answer_id=200)
        result = await resource.update_answer(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_delete_question(self):
        respx.post(f"{BASE_URL}/v1/qna/question/delete").respond(200, json={})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = DeleteQuestionRequest(question_id=8000)
        result = await resource.delete_question(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_delete_answer(self):
        respx.post(f"{BASE_URL}/v1/qna/answer/delete").respond(200, json={})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = DeleteAnswerRequest(question_id=8000, answer_id=200)
        result = await resource.delete_answer(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_delete_all(self):
        respx.delete(f"{BASE_URL}/v1/qna/question/deleteAll").respond(200, json={})
        resource = AsyncGoogleQnAResource(_async_transport())
        result = await resource.delete_all(business_id="biz-2")
        assert result is not None

    @respx.mock
    async def test_get_unanswered(self):
        respx.post(f"{BASE_URL}/v1/qna/unanswered/get").respond(200, json={"questions": []})
        resource = AsyncGoogleQnAResource(_async_transport())
        data = QnAListRequest(page_size=10)
        result = await resource.get_unanswered(business_id="biz-2", data=data)
        assert result is not None
