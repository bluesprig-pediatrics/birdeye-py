"""Models for Survey API endpoints."""

from __future__ import annotations

from typing import Any

from birdeye.models._base import BirdEyeModel


class Survey(BirdEyeModel):
    """A BirdEye survey entity."""

    survey_id: int | None = None
    name: str | None = None
    status: str | None = None
    responses: int | None = None
    question_count: int | None = None
    created: int | None = None
    last_modified: int | None = None


class SurveyListResponsesRequest(BirdEyeModel):
    """Request body for listing survey responses."""

    start_date: str | None = None
    end_date: str | None = None


class SurveyQuestion(BirdEyeModel):
    """A question in a survey page."""

    title: str | None = None
    type: str | None = None
    required: bool | None = None
    choices: list[Any] | None = None
    rows: list[Any] | None = None


class SurveyPage(BirdEyeModel):
    """A page in a survey."""

    title: str | None = None
    questions: list[SurveyQuestion] | None = None


class CreateSurveyRequest(BirdEyeModel):
    """Request body for creating a survey."""

    survey_name: str
    thank_you_message: str | None = None
    survey_type: str | None = None
    owner_email_id: str | None = None
    pages: list[SurveyPage] | None = None


class SurveySettings(BirdEyeModel):
    """Settings for a survey."""

    show_survey_title: bool | None = None
    show_question_number: bool | None = None
    show_progress_bar: bool | None = None
    show_logo: str | None = None
    theme_color: str | None = None
    subject: str | None = None
    message: str | None = None
    enable_thankyou_email: bool | None = None


class UserAccessItem(BirdEyeModel):
    """User access item for survey access control."""

    user_email: str | None = None
    role: str | None = None
    delete: bool | None = None


class SurveyAccess(BirdEyeModel):
    """Survey access control."""

    role: str | None = None


class AccessControl(BirdEyeModel):
    """Access control settings for a survey."""

    user_access_list: list[UserAccessItem] | None = None
    survey_access: SurveyAccess | None = None


class UpdateSurveySettingsRequest(BirdEyeModel):
    """Request body for updating survey settings."""

    survey_settings: SurveySettings | None = None
    access_control: AccessControl | None = None
