"""Google Q&A API resource (9 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.google_qna import (
    CreateAnswerRequest,
    CreateQuestionRequest,
    DeleteAnswerRequest,
    DeleteQuestionRequest,
    QnAListRequest,
    UpdateAnswerRequest,
    UpdateQuestionRequest,
)
from birdeye.resources._base import AsyncResource, SyncResource


class GoogleQnAResource(SyncResource):
    """Synchronous Google Q&A operations."""

    def create_question(self, *, business_id: str, data: CreateQuestionRequest) -> Any:
        """Create a new Google Q&A question for a business."""
        return self._post(
            "/v1/qna/question/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def create_answer(self, *, business_id: str, data: CreateAnswerRequest) -> Any:
        """Create an answer to a Google Q&A question."""
        return self._post(
            "/v1/qna/answer/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_question(self, *, business_id: str, data: UpdateQuestionRequest) -> Any:
        """Update a Google Q&A question."""
        return self._put(
            "/v1/qna/question/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def update_answer(self, *, business_id: str, data: UpdateAnswerRequest) -> Any:
        """Update an answer to a Google Q&A question."""
        return self._put(
            "/v1/qna/answer/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_question(self, *, business_id: str, data: DeleteQuestionRequest) -> Any:
        """Delete a Google Q&A question."""
        return self._post(
            "/v1/qna/question/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_answer(self, *, business_id: str, data: DeleteAnswerRequest) -> Any:
        """Delete an answer from a Google Q&A question."""
        return self._post(
            "/v1/qna/answer/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def delete_all(self, *, business_id: str) -> Any:
        """Delete all Google Q&A questions for a business."""
        return self._delete(
            "/v1/qna/question/deleteAll",
            params={"businessId": business_id},
        )

    def get_all(self, *, business_id: str, data: QnAListRequest) -> Any:
        """Get all Google Q&A entries for a business."""
        return self._post(
            "/v1/qna/get",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    def get_unanswered(self, *, business_id: str, data: QnAListRequest) -> Any:
        """Get unanswered Google Q&A questions for a business."""
        return self._post(
            "/v1/qna/unanswered/get",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )


class AsyncGoogleQnAResource(AsyncResource):
    """Asynchronous Google Q&A operations."""

    async def create_question(self, *, business_id: str, data: CreateQuestionRequest) -> Any:
        """Create a new Google Q&A question for a business."""
        return await self._post(
            "/v1/qna/question/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def create_answer(self, *, business_id: str, data: CreateAnswerRequest) -> Any:
        """Create an answer to a Google Q&A question."""
        return await self._post(
            "/v1/qna/answer/create",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_question(self, *, business_id: str, data: UpdateQuestionRequest) -> Any:
        """Update a Google Q&A question."""
        return await self._put(
            "/v1/qna/question/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def update_answer(self, *, business_id: str, data: UpdateAnswerRequest) -> Any:
        """Update an answer to a Google Q&A question."""
        return await self._put(
            "/v1/qna/answer/update",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_question(self, *, business_id: str, data: DeleteQuestionRequest) -> Any:
        """Delete a Google Q&A question."""
        return await self._post(
            "/v1/qna/question/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_answer(self, *, business_id: str, data: DeleteAnswerRequest) -> Any:
        """Delete an answer from a Google Q&A question."""
        return await self._post(
            "/v1/qna/answer/delete",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def delete_all(self, *, business_id: str) -> Any:
        """Delete all Google Q&A questions for a business."""
        return await self._delete(
            "/v1/qna/question/deleteAll",
            params={"businessId": business_id},
        )

    async def get_all(self, *, business_id: str, data: QnAListRequest) -> Any:
        """Get all Google Q&A entries for a business."""
        return await self._post(
            "/v1/qna/get",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )

    async def get_unanswered(self, *, business_id: str, data: QnAListRequest) -> Any:
        """Get unanswered Google Q&A questions for a business."""
        return await self._post(
            "/v1/qna/unanswered/get",
            params={"businessId": business_id},
            json=data.model_dump(by_alias=True, exclude_none=True),
        )
