from birdeye.models.listing import (
    ListingDatapointsRequest,
    ListingInsightsRequest,
    ListingKeywordsRequest,
    MenuDetailsRequest,
)


def test_listing_insights_request():
    req = ListingInsightsRequest(
        business_numbers=[156387109031976],
        start_date="2010-02-01",
        end_date="2022-02-01",
        view_mode=["Mobile", "Desktop"],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumbers"] == [156387109031976]
    assert data["startDate"] == "2010-02-01"
    assert "Mobile" in data["viewMode"]


def test_listing_datapoints_request_camel():
    req = ListingDatapointsRequest(
        business_numbers=[123],
        group_by_type="year",
        start_date="2022-01-01",
        end_date="2022-12-31",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "groupByType" in data
    assert "group_by_type" not in data
    assert data["groupByType"] == "year"


def test_menu_details_request():
    req = MenuDetailsRequest(business_numbers=[123, 456])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumbers"] == [123, 456]
