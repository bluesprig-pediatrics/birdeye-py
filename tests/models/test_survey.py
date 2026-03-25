from birdeye.models.survey import (
    CreateSurveyRequest,
    Survey,
    SurveyListResponsesRequest,
    SurveyPage,
    SurveyQuestion,
)


def test_survey_from_api_response():
    data = {
        "surveyId": 535,
        "name": "Customer Satisfaction",
        "status": "new",
        "responses": 0,
        "questionCount": 4,
    }
    survey = Survey.model_validate(data)
    assert survey.survey_id == 535
    assert survey.name == "Customer Satisfaction"
    assert survey.question_count == 4


def test_survey_serializes_to_camel():
    survey = Survey(survey_id=1, name="Test Survey", status="active")
    data = survey.model_dump(by_alias=True, exclude_none=True)
    assert "surveyId" in data
    assert "survey_id" not in data


def test_create_survey_request():
    req = CreateSurveyRequest(
        survey_name="Experience Survey",
        thank_you_message="Thank you!",
        survey_type="traditional",
        owner_email_id="test@test.com",
        pages=[
            SurveyPage(
                questions=[
                    SurveyQuestion(title="How was your experience?", type="rating")
                ]
            )
        ],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["surveyName"] == "Experience Survey"
    assert data["thankYouMessage"] == "Thank you!"
    assert len(data["pages"]) == 1


def test_survey_list_responses_request():
    req = SurveyListResponsesRequest(
        start_date="07/03/2018 06:30:00",
        end_date="07/23/2018 06:45:00",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["startDate"] == "07/03/2018 06:30:00"
    assert data["endDate"] == "07/23/2018 06:45:00"
