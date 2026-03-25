import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.contact import Contact, GetContactRequest, SaveContactRequest
from birdeye.resources.contact import AsyncContactResource, ContactResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestContactResourceSync:
    @respx.mock
    def test_save(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/saveCustomer").respond(
            200, json={"id": 115339282, "firstName": "Michael", "email": "michael@test.com"}
        )
        resource = ContactResource(_sync_transport())
        req = SaveContactRequest(first_name="Michael", last_name="Scott", email="michael@test.com")
        result = resource.save(business_id="123", data=req)
        assert isinstance(result, Contact)
        assert result.first_name == "Michael"

    @respx.mock
    def test_get(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/getCustomer").respond(
            200, json={"id": 115339282, "firstName": "Michael"}
        )
        resource = ContactResource(_sync_transport())
        req = GetContactRequest(email="michael@test.com")
        result = resource.get(business_id="123", data=req)
        assert isinstance(result, Contact)
        assert result.id == 115339282

    @respx.mock
    def test_delete_by_id(self):
        respx.delete(f"{BASE_URL}/v1/customer/id/999").respond(200, json={})
        resource = ContactResource(_sync_transport())
        resource.delete_by_id(customer_id="999")

    @respx.mock
    def test_checkin(self):
        from birdeye.models.contact import CheckinRequest

        respx.post(f"{BASE_URL}/v1/customer/checkin").respond(200, json={"success": True})
        resource = ContactResource(_sync_transport())
        req = CheckinRequest(name="Steve Smith", email_id="steve@test.com", phone="408-xxx-xxxx")
        result = resource.checkin(bid="123", data=req)
        assert result is not None


class TestContactResourceAsync:
    @respx.mock
    async def test_save(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/saveCustomer").respond(
            200, json={"id": 1, "firstName": "John"}
        )
        resource = AsyncContactResource(_async_transport())
        req = SaveContactRequest(first_name="John", last_name="Doe", email="john@test.com")
        result = await resource.save(business_id="123", data=req)
        assert isinstance(result, Contact)
