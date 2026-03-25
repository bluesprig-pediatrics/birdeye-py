from birdeye.models.custom_fields import (
    AssociateCustomFieldRequest,
    CreateCustomFieldRequest,
    CustomField,
    UpdateCustomFieldRequest,
)


def test_custom_field_from_api_response():
    data = {
        "fieldId": 376,
        "fieldName": "colours",
        "fieldDescription": "This custom field contains list of colours",
        "type": "DROPDOWN_MULTI",
        "defaultValue": "Green",
    }
    field = CustomField.model_validate(data)
    assert field.field_id == 376
    assert field.field_name == "colours"
    assert field.type == "DROPDOWN_MULTI"


def test_custom_field_serializes_to_camel():
    field = CustomField(field_id=1, field_name="test", type="TEXT")
    data = field.model_dump(by_alias=True, exclude_none=True)
    assert "fieldId" in data
    assert "fieldName" in data
    assert "field_id" not in data


def test_create_custom_field_request():
    req = CreateCustomFieldRequest(
        field_name="colours",
        type="DROPDOWN_MULTI",
        field_description="list of colours",
        drop_down_options=["Blue", "Green", "Red"],
        filterable="false",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["fieldName"] == "colours"
    assert data["type"] == "DROPDOWN_MULTI"
    assert data["dropDownOptions"] == ["Blue", "Green", "Red"]


def test_update_custom_field_request():
    req = UpdateCustomFieldRequest(
        default_value="Blue",
        is_hidden="false",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["defaultValue"] == "Blue"
    assert data["isHidden"] == "false"


def test_associate_custom_field_request():
    req = AssociateCustomFieldRequest(
        business_number=1234567890,
        field_id=376,
        field_value="Green",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumber"] == 1234567890
    assert data["fieldId"] == 376
    assert data["fieldValue"] == "Green"
