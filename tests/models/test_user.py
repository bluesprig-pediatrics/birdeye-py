from birdeye.models.user import CreateUserRequest, User


def test_user_from_api_response():
    data = {
        "userId": "u123",
        "firstName": "Rhonda",
        "lastName": "Spears",
        "userEmailId": "rhonda@example.com",
        "userRole": "owner",
    }
    user = User.model_validate(data)
    assert user.user_id == "u123"
    assert user.first_name == "Rhonda"
    assert user.user_role == "owner"


def test_user_serializes_to_camel():
    user = User(user_id="u1", first_name="John", last_name="Doe")
    data = user.model_dump(by_alias=True, exclude_none=True)
    assert "userId" in data
    assert "firstName" in data
    assert "user_id" not in data


def test_create_user_request():
    req = CreateUserRequest(
        first_name="Rhonda",
        last_name="Spears",
        user_email_id="rhonda.spears@example.com",
        phone="408-xxx-xxxx",
        user_role="owner",
        send_invite=True,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["firstName"] == "Rhonda"
    assert data["userEmailId"] == "rhonda.spears@example.com"
    assert data["sendInvite"] is True
