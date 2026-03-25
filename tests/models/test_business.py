from birdeye.models.business import (
    Business,
    BusinessSearchResult,
    CreateBusinessRequest,
)


def test_business_from_api_response():
    data = {
        "businessId": "123",
        "name": "Test Biz",
        "phone": "408-555-1234",
        "city": "San Jose",
    }
    biz = Business.model_validate(data)
    assert biz.business_id == "123"
    assert biz.name == "Test Biz"
    assert biz.city == "San Jose"


def test_business_serializes_to_camel():
    biz = Business(business_id="123", name="Test")
    data = biz.model_dump(by_alias=True, exclude_none=True)
    assert "businessId" in data
    assert "business_id" not in data


def test_create_business_request():
    req = CreateBusinessRequest(
        business_name="New Biz",
        zip="95101",
        type="restaurant",
        phone="408-555-0000",
    )
    data = req.model_dump(by_alias=True)
    assert data["businessName"] == "New Biz"


def test_business_search_result():
    data = {
        "totalCount": 1,
        "startIndex": 0,
        "count": 10,
        "items": [{"businessId": "123", "name": "Biz"}],
    }
    result = BusinessSearchResult.model_validate(data)
    assert result.total_count == 1
    assert len(result.items) == 1
    assert result.items[0].business_id == "123"
