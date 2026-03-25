import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.contact import Contact, GetContactRequest, UpsertContactV2Request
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
        from birdeye.models.contact import OptOutFeedRequest

        respx.post(f"{BASE_URL}/v1/contact/external/preferences/update-feed").respond(
            200, json={"contacts": []}
        )
        resource = ContactV2Resource(_sync_transport())
        req = OptOutFeedRequest(start=1693570640000, end=1693657040000, subscription_status=["opted-out"])
        result = resource.get_opted_out(data=req)
        assert result is not None


class TestContactV2ResourceAsync:
    @respx.mock
    async def test_upsert(self):
        respx.post(f"{BASE_URL}/v1/contact/external/preferences/saveCustomer").respond(
            200, json={"id": 1, "firstName": "Alice"}
        )
        resource = AsyncContactV2Resource(_async_transport())
        req = UpsertContactV2Request(first_name="Alice", last_name="Smith", email="alice@test.com")
        result = await resource.upsert(data=req)
        assert isinstance(result, Contact)
