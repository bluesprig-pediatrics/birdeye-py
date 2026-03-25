from birdeye.models.integration import (
    AddBusinessIntegrationMappingRequest,
    IntegrationProperty,
)


def test_integration_property():
    prop = IntegrationProperty(property_key="location_id", property_value="12345")
    data = prop.model_dump(by_alias=True, exclude_none=True)
    assert data["propertyKey"] == "location_id"
    assert data["propertyValue"] == "12345"


def test_add_business_integration_mapping_request():
    props = [IntegrationProperty(property_key="prop_key", property_value="1234567")]
    req = AddBusinessIntegrationMappingRequest(
        business_number=166015909542313,
        integration_group_id=12345,
        active=True,
        integration_properties=props,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumber"] == 166015909542313
    assert data["integrationGroupId"] == 12345
    assert data["active"] is True
    assert len(data["integrationProperties"]) == 1


def test_add_mapping_request_camel():
    req = AddBusinessIntegrationMappingRequest(
        business_number=123,
        integration_group_id=456,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "businessNumber" in data
    assert "integrationGroupId" in data
    assert "business_number" not in data
