from birdeye.models.campaign import (
    CampaignRequestUrlRequest,
    DefaultReviewSourcesRequest,
)


def test_campaign_request_url_request():
    req = CampaignRequestUrlRequest(
        business_id="100018055",
        customer_id=39870987,
        survey_id=6102,
        template_id=1133204,
        checkin_id=123456,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessId"] == "100018055"
    assert data["customerId"] == 39870987
    assert data["surveyId"] == 6102


def test_default_review_sources_request():
    req = DefaultReviewSourcesRequest(
        business_id="100018055",
        review_sources=["google", "facebook"],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessId"] == "100018055"
    assert data["reviewSources"] == ["google", "facebook"]
