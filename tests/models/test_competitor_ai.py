from birdeye.models.competitor_ai import (
    CompetitorAIReviewMetricsRequest,
    CompetitorAIReviewRequest,
)


def test_competitor_ai_review_request():
    req = CompetitorAIReviewRequest(
        business_numbers=[123, 456],
        from_date="04/01/2024",
        to_date="08/03/2025",
        sources=["google"],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumbers"] == [123, 456]
    assert data["fromDate"] == "04/01/2024"
    assert data["sources"] == ["google"]


def test_competitor_ai_metrics_request_camel():
    req = CompetitorAIReviewMetricsRequest(
        brand_ids=[1, 2],
        competitor_location_ids=[10, 20],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "brandIds" in data
    assert "competitorLocationIds" in data
    assert "brand_ids" not in data
