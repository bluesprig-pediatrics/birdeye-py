from birdeye.models.insight_ai import InsightExperienceRequest


def test_insight_experience_request():
    req = InsightExperienceRequest(
        review_sources=["Google", "Facebook"],
        ratings=["0", "1", "5"],
        business_numbers=[172957184851864],
        start_date="02/25/2025",
        end_date="02/01/2026",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["reviewSources"] == ["Google", "Facebook"]
    assert data["businessNumbers"] == [172957184851864]
    assert data["startDate"] == "02/25/2025"


def test_insight_experience_request_camel_roundtrip():
    req = InsightExperienceRequest(review_sources=["Google"], start_date="01/01/2025", end_date="12/31/2025")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "reviewSources" in data
    assert "review_sources" not in data
    assert "startDate" in data
