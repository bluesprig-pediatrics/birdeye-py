from birdeye.models.competitor import (
    AggregationUrlRequest,
    CompetitorInfo,
    CompetitorInsightRequest,
    CompetitorReviewRequest,
    CreateCompetitorEnterpriseRequest,
)


def test_create_competitor_enterprise_request():
    req = CreateCompetitorEnterpriseRequest(
        business_name="Test Corp",
        user_email_id="user@test.com",
        country_code="US",
        competitor_id=100037693,
        type="Product",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessName"] == "Test Corp"
    assert data["userEmailId"] == "user@test.com"
    assert data["competitorId"] == 100037693


def test_competitor_review_request():
    req = CompetitorReviewRequest(
        from_date="04/01/2013",
        sources=["google", "citysearch"],
        ratings=[1, 2, 3, 4, 5],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["fromDate"] == "04/01/2013"
    assert "google" in data["sources"]


def test_competitor_insight_request_with_competitors():
    req = CompetitorInsightRequest(
        source_type="review",
        start_date="01/01/2024",
        end_date="12/31/2024",
        competitors=[CompetitorInfo(competitor_id=530846, comp_account_ids=[162426, 144352])],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["sourceType"] == "review"
    assert len(data["competitors"]) == 1
    assert data["competitors"][0]["competitorId"] == 530846
