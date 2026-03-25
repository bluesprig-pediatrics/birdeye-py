from birdeye.models.google_qna import (
    CreateAnswerRequest,
    CreateQuestionRequest,
    DeleteAnswerRequest,
    QnAListRequest,
    UpdateQuestionRequest,
)


def test_create_question_request():
    req = CreateQuestionRequest(question="What are your hours?", answer="9-5 daily")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["question"] == "What are your hours?"
    assert data["answer"] == "9-5 daily"


def test_create_answer_request_camel():
    req = CreateAnswerRequest(question_id=7812, answer="Open Monday-Friday")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "questionId" in data
    assert "question_id" not in data
    assert data["questionId"] == 7812


def test_qna_list_request():
    req = QnAListRequest(start_index=0, page_size=25)
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["startIndex"] == 0
    assert data["pageSize"] == 25


def test_update_question_request():
    req = UpdateQuestionRequest(question_id=7812, question="Updated question?")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["questionId"] == 7812
