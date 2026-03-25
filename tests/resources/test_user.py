import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.user import User
from birdeye.resources.user import AsyncUserResource, UserResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestUserResourceSync:
    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/user/details").respond(
            200, json={"userId": "u1", "firstName": "Rhonda", "userEmailId": "r@test.com"}
        )
        resource = UserResource(_sync_transport())
        result = resource.get(email="r@test.com")
        assert isinstance(result, User)
        assert result.user_id == "u1"

    @respx.mock
    def test_create(self):
        from birdeye.models.user import CreateUserRequest

        respx.post(f"{BASE_URL}/v1/user/signup/v2").respond(
            200, json={"userId": "u2", "firstName": "Bob", "userEmailId": "bob@test.com"}
        )
        resource = UserResource(_sync_transport())
        req = CreateUserRequest(first_name="Bob", last_name="Smith", user_email_id="bob@test.com")
        result = resource.create(data=req)
        assert isinstance(result, User)
        assert result.first_name == "Bob"

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/user/remove").respond(200, json={})
        resource = UserResource(_sync_transport())
        resource.delete(bid="123", email="r@test.com")

    @respx.mock
    def test_forgot_password(self):
        respx.post(f"{BASE_URL}/v1/user/forgotpassword").respond(200, json={"success": True})
        resource = UserResource(_sync_transport())
        result = resource.forgot_password(email="r@test.com")
        assert result is not None


class TestUserResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/user/details").respond(
            200, json={"userId": "u1", "firstName": "Rhonda"}
        )
        resource = AsyncUserResource(_async_transport())
        result = await resource.get(email="r@test.com")
        assert isinstance(result, User)
