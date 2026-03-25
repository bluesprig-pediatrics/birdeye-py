from birdeye.models.report import (
    ComparisonFilter,
    ReportRequest,
    ResponseRateReportRequest,
    ReviewCountRatingRequest,
    ReviewSiteReportRequest,
)


def test_report_request():
    req = ReportRequest(
        source_aliases=["google", "citysearch"],
        business_numbers=["943967608"],
        months=12,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["sourceAliases"] == ["google", "citysearch"]
    assert data["months"] == 12


def test_review_site_report_request():
    req = ReviewSiteReportRequest(
        review_sites=["2", "110"],
        start_date="10/08/2019",
        end_date="01/15/2020",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["reviewSites"] == ["2", "110"]
    assert data["startDate"] == "10/08/2019"


def test_response_rate_report_request():
    filter_ = ComparisonFilter(start_date="01/01/2025", end_date="01/10/2025")
    req = ResponseRateReportRequest(
        review_sites=[2, 1, 110],
        business_numbers=[172957184851864],
        start_date="02/25/2025",
        end_date="02/01/2026",
        comparison_filter=filter_,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["reviewSites"] == [2, 1, 110]
    assert data["startDate"] == "02/25/2025"
    assert data["comparisonFilter"]["startDate"] == "01/01/2025"


def test_review_count_rating_request():
    req = ReviewCountRatingRequest(
        business_numbers=[145308764185002],
        source_alias=["google", "citysearch"],
        from_date="04/01/2013",
        to_date="05/3/2015",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumbers"] == [145308764185002]
    assert data["sourceAlias"] == ["google", "citysearch"]
