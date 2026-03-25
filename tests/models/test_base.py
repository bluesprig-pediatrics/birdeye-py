from birdeye.models._base import BirdEyeModel


class SampleModel(BirdEyeModel):
    first_name: str
    last_name: str
    business_id: str | None = None


def test_snake_to_camel_serialization():
    m = SampleModel(first_name="John", last_name="Doe")
    data = m.model_dump(by_alias=True)
    assert data["firstName"] == "John"
    assert data["lastName"] == "Doe"


def test_camel_to_snake_deserialization():
    m = SampleModel.model_validate(
        {"firstName": "John", "lastName": "Doe", "businessId": "123"}
    )
    assert m.first_name == "John"
    assert m.last_name == "Doe"
    assert m.business_id == "123"


def test_populate_by_name():
    m = SampleModel(first_name="John", last_name="Doe")
    assert m.first_name == "John"


def test_extra_fields_allowed():
    m = SampleModel.model_validate(
        {"firstName": "John", "lastName": "Doe", "unknownField": "value"}
    )
    assert m.first_name == "John"
    assert m.model_extra is not None
    assert m.model_extra["unknownField"] == "value"
