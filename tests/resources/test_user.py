import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.user import CreateUserRequest, UpdateUserRequest, User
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


    @respx.mock
    def test_update(self):
        respx.put(f"{BASE_URL}/v1/user/updateUser").respond(200, json={"success": True})
        resource = UserResource(_sync_transport())
        req = UpdateUserRequest(first_name="Updated", last_name="Name")
        result = resource.update(user_email_id="r@test.com", ent_user="ent1", data=req)
        assert result is not None

    @respx.mock
    def test_update_no_data(self):
        respx.put(f"{BASE_URL}/v1/user/updateUser").respond(200, json={"success": True})
        resource = UserResource(_sync_transport())
        result = resource.update(user_email_id="r@test.com")
        assert result is not None


class TestUserResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/user/details").respond(200, json={"userId": "u1", "firstName": "Rhonda"})
        resource = AsyncUserResource(_async_transport())
        result = await resource.get(email="r@test.com")
        assert isinstance(result, User)

    @respx.mock
    async def test_create(self):
        respx.post(f"{BASE_URL}/v1/user/signup/v2").respond(200, json={"userId": "u3", "firstName": "Charlie"})
        resource = AsyncUserResource(_async_transport())
        req = CreateUserRequest(first_name="Charlie", last_name="Brown", user_email_id="charlie@test.com")
        result = await resource.create(data=req)
        assert isinstance(result, User)

    @respx.mock
    async def test_update(self):
        respx.put(f"{BASE_URL}/v1/user/updateUser").respond(200, json={})
        resource = AsyncUserResource(_async_transport())
        req = UpdateUserRequest(phone="555-0000")
        result = await resource.update(user_email_id="charlie@test.com", data=req)
        assert result is not None

    @respx.mock
    async def test_update_with_ent_user(self):
        respx.put(f"{BASE_URL}/v1/user/updateUser").respond(200, json={})
        resource = AsyncUserResource(_async_transport())
        req = UpdateUserRequest(first_name="Updated")
        result = await resource.update(user_email_id="charlie@test.com", ent_user="ent1", data=req)
        assert result is not None

    @respx.mock
    async def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/user/remove").respond(200, json={})
        resource = AsyncUserResource(_async_transport())
        await resource.delete(bid="123", email="charlie@test.com")

    @respx.mock
    async def test_forgot_password(self):
        respx.post(f"{BASE_URL}/v1/user/forgotpassword").respond(200, json={"success": True})
        resource = AsyncUserResource(_async_transport())
        result = await resource.forgot_password(email="charlie@test.com")
        assert result is not None
