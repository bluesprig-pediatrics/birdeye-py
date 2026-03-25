from birdeye.models.contact import (
    ChangePermissionRequest,
    CheckinRequest,
    Contact,
    ContactCustomField,
    SaveContactRequest,
)


def test_contact_from_api_response():
    data = {
        "id": 115339282,
        "firstName": "Michael",
        "lastName": "Scott",
        "email": "michael@test.com",
        "phone": "(212) xxx-xxxx",
    }
    contact = Contact.model_validate(data)
    assert contact.id == 115339282
    assert contact.first_name == "Michael"
    assert contact.email == "michael@test.com"


def test_contact_serializes_to_camel():
    contact = Contact(id=1, first_name="John", last_name="Doe", email="john@test.com")
    data = contact.model_dump(by_alias=True, exclude_none=True)
    assert "firstName" in data
    assert "lastName" in data
    assert "first_name" not in data


def test_save_contact_request():
    req = SaveContactRequest(
        first_name="Michael",
        last_name="Scott",
        email="michael@test.com",
        phone="(212) xxx-xxxx",
        country_code="US",
        email_optin=True,
        sms_optin=True,
        business_ids=[161458406365307],
        tags=["Tag One"],
        custom_fields=[ContactCustomField(field_name="Company", type="text", field_value="Dunder Mifflin")],
        external_id="ABC123",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["firstName"] == "Michael"
    assert data["emailOptin"] is True
    assert data["businessIds"] == [161458406365307]
    assert data["customFields"][0]["fieldName"] == "Company"


def test_checkin_request():
    req = CheckinRequest(
        name="Steve Smith",
        email_id="steve@test.com",
        phone="408-xxx-xxxx",
        sms_enabled=1,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["name"] == "Steve Smith"
    assert data["emailId"] == "steve@test.com"
    assert data["smsEnabled"] == 1


def test_change_permission_request():
    req = ChangePermissionRequest(
        permission="both-unsubscribed",
        email=["test1@mail.in"],
        phone=["2345654326"],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["permission"] == "both-unsubscribed"
    assert data["email"] == ["test1@mail.in"]
