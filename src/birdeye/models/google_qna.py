"""Models for Google Q&A API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CreateQuestionRequest(BirdEyeModel):
    """Request body for creating a question."""

    question: str | None = None
    answer: str | None = None


class CreateAnswerRequest(BirdEyeModel):
    """Request body for creating an answer."""

    question_id: int | None = None
    answer: str | None = None


class UpdateQuestionRequest(BirdEyeModel):
    """Request body for updating a question."""

    question_id: int | None = None
    question: str | None = None


class UpdateAnswerRequest(BirdEyeModel):
    """Request body for updating an answer."""

    question_id: int | None = None
    answer_id: int | None = None
    question: str | None = None


class DeleteQuestionRequest(BirdEyeModel):
    """Request body for deleting a question."""

    question_id: int | None = None


class DeleteAnswerRequest(BirdEyeModel):
    """Request body for deleting an answer."""

    question_id: int | None = None
    answer_id: int | None = None


class QnAListRequest(BirdEyeModel):
    """Request body for listing Q&A."""

    start_index: int | None = None
    page_size: int | None = None
