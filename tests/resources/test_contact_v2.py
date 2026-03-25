import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.contact import (
    ChangePermissionRequest,
    CheckinV2Request,
    Contact,
    GetContactRequest,
    OptOutFeedRequest,
    UpsertContactV2Request,
)
from birdeye.resources.contact_v2 import AsyncContactV2Resource, ContactV2Resource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestContactV2ResourceSync:
    @respx.mock
    def test_upsert(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/saveCustomer").respond(
            200, json={"id": 115339282, "firstName": "Michael", "email": "michael@test.com"}
        )
        resource = ContactV2Resource(_sync_transport())
        req = UpsertContactV2Request(
            first_name="Michael",
            last_name="Scott",
            email="michael@test.com",
        )
        result = resource.upsert(data=req)
        assert isinstance(result, Contact)
        assert result.first_name == "Michael"

    @respx.mock
    def test_retrieve(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/getCustomer").respond(
            200, json={"id": 115339282, "email": "test@test.com"}
        )
        resource = ContactV2Resource(_sync_transport())
        req = GetContactRequest(email="test@test.com")
        result = resource.retrieve(data=req)
        assert isinstance(result, Contact)
        assert result.id == 115339282

    @respx.mock
    def test_get_opted_out(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/update-feed").respond(200, json={"contacts": []})
        resource = ContactV2Resource(_sync_transport())
        req = OptOutFeedRequest(start=1693570640000, end=1693657040000, subscription_status=["opted-out"])
        result = resource.get_opted_out(data=req)
        assert result is not None

    @respx.mock
    def test_checkin(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/checkin").respond(200, json={"success": True})
        resource = ContactV2Resource(_sync_transport())
        req = CheckinV2Request(name="Test User", email_id="test@example.com")
        result = resource.checkin(data=req)
        assert result is not None

    @respx.mock
    def test_update_preferences(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/change-permission").respond(200, json={"success": True})
        resource = ContactV2Resource(_sync_transport())
        req = ChangePermissionRequest(permission="subscribe", email=["test@example.com"])
        result = resource.update_preferences(data=req)
        assert result is not None


class TestContactV2ResourceAsync:
    @respx.mock
    async def test_upsert(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/saveCustomer").respond(200, json={"id": 1, "firstName": "Alice"})
        resource = AsyncContactV2Resource(_async_transport())
        req = UpsertContactV2Request(first_name="Alice", last_name="Smith", email="alice@test.com")
        result = await resource.upsert(data=req)
        assert isinstance(result, Contact)

    @respx.mock
    async def test_retrieve(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/getCustomer").respond(200, json={"id": 2})
        resource = AsyncContactV2Resource(_async_transport())
        req = GetContactRequest(email="async@test.com")
        result = await resource.retrieve(data=req)
        assert isinstance(result, Contact)

    @respx.mock
    async def test_checkin(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/checkin").respond(200, json={"success": True})
        resource = AsyncContactV2Resource(_async_transport())
        req = CheckinV2Request(name="Async User", email_id="async@test.com")
        result = await resource.checkin(data=req)
        assert result is not None

    @respx.mock
    async def test_update_preferences(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/change-permission").respond(200, json={})
        resource = AsyncContactV2Resource(_async_transport())
        req = ChangePermissionRequest(permission="unsubscribe", phone=["555-1234"])
        result = await resource.update_preferences(data=req)
        assert result is not None

    @respx.mock
    async def test_get_opted_out(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/update-feed").respond(200, json={})
        resource = AsyncContactV2Resource(_async_transport())
        req = OptOutFeedRequest(start=0, end=100)
        result = await resource.get_opted_out(data=req)
        assert result is not None
