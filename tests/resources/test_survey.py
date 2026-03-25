import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.survey import (
    CreateSurveyRequest,
    Survey,
    SurveyListResponsesRequest,
    UpdateSurveySettingsRequest,
)
from birdeye.resources.survey import AsyncSurveyResource, SurveyResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestSurveyResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/survey/535").respond(200, json={"surveyId": 535, "name": "Customer Survey", "status": "active"})
        resource = SurveyResource(_sync_transport())
        result = resource.get(survey_id="535")
        assert isinstance(result, Survey)
        assert result.survey_id == 535

    @respx.mock
    def test_get_all(self):
        respx.get(f"{BASE_URL}/v1/survey/business/123/all").respond(200, json=[{"surveyId": 535, "name": "Survey 1"}])
        resource = SurveyResource(_sync_transport())
        result = resource.get_all(business_id="123")
        assert result is not None

    @respx.mock
    def test_create(self):
        respx.post(f"{BASE_URL}/v1/survey/external/create/123").respond(200, json={"surveyId": 600, "name": "New Survey"})
        resource = SurveyResource(_sync_transport())
        req = CreateSurveyRequest(survey_name="New Survey")
        result = resource.create(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_list_responses(self):
        respx.post(f"{BASE_URL}/v1/survey/ext/list/responses/535").respond(200, json={"responses": [], "total": 0})
        resource = SurveyResource(_sync_transport())
        req = SurveyListResponsesRequest(start_date="07/01/2018", end_date="07/31/2018")
        result = resource.list_responses(survey_id="535", data=req)
        assert result is not None


    @respx.mock
    def test_get_with_params(self):
        respx.get(f"{BASE_URL}/v1/survey/535").respond(200, json={"surveyId": 535, "name": "Survey", "status": "active"})
        resource = SurveyResource(_sync_transport())
        result = resource.get(survey_id="535", business_id="123", lang="en")
        assert isinstance(result, Survey)

    @respx.mock
    def test_list_responses_with_all_params(self):
        respx.post(f"{BASE_URL}/v1/survey/ext/list/responses/535").respond(200, json={"responses": []})
        resource = SurveyResource(_sync_transport())
        result = resource.list_responses(
            survey_id="535",
            business_number="biz1",
            page=0,
            size=25,
            sortby="date",
            sorder="asc",
            include_ticket_id=True,
        )
        assert result is not None

    @respx.mock
    def test_get_all_with_params(self):
        respx.get(f"{BASE_URL}/v1/survey/business/123/all").respond(200, json=[])
        resource = SurveyResource(_sync_transport())
        result = resource.get_all(business_id="123", sortby="name", sorder="asc", search_str="test")
        assert result is not None

    @respx.mock
    def test_submit(self):
        respx.post(f"{BASE_URL}/v1/survey/535/submit").respond(200, json={"success": True})
        resource = SurveyResource(_sync_transport())
        result = resource.submit(survey_id="535", business_id="123", data={"answer": "yes"})
        assert result is not None

    @respx.mock
    def test_submit_no_business_id(self):
        respx.post(f"{BASE_URL}/v1/survey/535/submit").respond(200, json={"success": True})
        resource = SurveyResource(_sync_transport())
        result = resource.submit(survey_id="535")
        assert result is not None

    @respx.mock
    def test_update_settings(self):
        respx.post(f"{BASE_URL}/v1/survey/535/settings/update").respond(200, json={"success": True})
        resource = SurveyResource(_sync_transport())
        req = UpdateSurveySettingsRequest()
        result = resource.update_settings(survey_id="535", business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_update_settings_no_data(self):
        respx.post(f"{BASE_URL}/v1/survey/535/settings/update").respond(200, json={"success": True})
        resource = SurveyResource(_sync_transport())
        result = resource.update_settings(survey_id="535")
        assert result is not None


class TestSurveyResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/survey/100").respond(200, json={"surveyId": 100, "name": "Async Survey", "status": "new"})
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.get(survey_id="100")
        assert isinstance(result, Survey)
        assert result.survey_id == 100

    @respx.mock
    async def test_get_with_params(self):
        respx.get(f"{BASE_URL}/v1/survey/200").respond(200, json={"surveyId": 200, "name": "Survey", "status": "active"})
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.get(survey_id="200", business_id="biz-1", lang="en")
        assert isinstance(result, Survey)

    @respx.mock
    async def test_submit(self):
        respx.post(f"{BASE_URL}/v1/survey/535/submit").respond(200, json={"success": True})
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.submit(survey_id="535", data={"answer": "no"})
        assert result is not None

    @respx.mock
    async def test_list_responses(self):
        respx.post(f"{BASE_URL}/v1/survey/ext/list/responses/535").respond(200, json={"responses": [], "total": 0})
        resource = AsyncSurveyResource(_async_transport())
        req = SurveyListResponsesRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = await resource.list_responses(survey_id="535", business_number="123", page=0, size=25,
                                                sortby="date", sorder="asc", include_ticket_id=True, data=req)
        assert result is not None

    @respx.mock
    async def test_get_all(self):
        respx.get(f"{BASE_URL}/v1/survey/business/123/all").respond(200, json=[])
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.get_all(business_id="123", sortby="name", sorder="asc", search_str="test")
        assert result is not None

    @respx.mock
    async def test_create(self):
        respx.post(f"{BASE_URL}/v1/survey/external/create/123").respond(200, json={"surveyId": 700})
        resource = AsyncSurveyResource(_async_transport())
        req = CreateSurveyRequest(survey_name="Async Survey")
        result = await resource.create(business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_update_settings(self):
        respx.post(f"{BASE_URL}/v1/survey/535/settings/update").respond(200, json={"success": True})
        resource = AsyncSurveyResource(_async_transport())
        req = UpdateSurveySettingsRequest()
        result = await resource.update_settings(survey_id="535", business_id="123", data=req)
        assert result is not None

    @respx.mock
    async def test_submit_with_business_id(self):
        respx.post(f"{BASE_URL}/v1/survey/535/submit").respond(200, json={"success": True})
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.submit(survey_id="535", business_id="123")
        assert result is not None

    @respx.mock
    async def test_list_responses_with_all_params(self):
        respx.post(f"{BASE_URL}/v1/survey/ext/list/responses/535").respond(200, json={"responses": []})
        resource = AsyncSurveyResource(_async_transport())
        result = await resource.list_responses(
            survey_id="535",
            business_number="biz1",
            page=0,
            size=25,
            sortby="date",
            sorder="asc",
            include_ticket_id=False,
        )
        assert result is not None
