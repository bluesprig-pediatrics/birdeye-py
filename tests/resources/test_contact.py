import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.contact import (
    ChangePermissionRequest,
    CheckinRequest,
    Contact,
    ContactDetailsRequest,
    ContactListRequest,
    ContactUsRequest,
    DeleteContactRequest,
    GetContactRequest,
    OptOutFeedRequest,
    SaveContactRequest,
)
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
        respx.post(f"{BASE_URL}/v1/customer-v2/external/getCustomer").respond(200, json={"id": 115339282, "firstName": "Michael"})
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


    @respx.mock
    def test_delete(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/deleteCustomer").respond(200, json={})
        resource = ContactResource(_sync_transport())
        req = DeleteContactRequest(id=999)
        resource.delete(business_id="123", data=req)

    @respx.mock
    def test_get_activity_log(self):
        respx.get(f"{BASE_URL}/v1/customer/history/cust-1").respond(200, json=[{"action": "checkin"}])
        resource = ContactResource(_sync_transport())
        result = resource.get_activity_log(customer_id="cust-1", business_id="123", start_date="01/01/2024", end_date="12/31/2024")
        assert result is not None

    @respx.mock
    def test_change_permission(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/change-permission").respond(200, json={"success": True})
        resource = ContactResource(_sync_transport())
        req = ChangePermissionRequest(permission="subscribe", email=["test@example.com"])
        result = resource.change_permission(data=req)
        assert result is not None

    @respx.mock
    def test_list_contacts(self):
        respx.post(f"{BASE_URL}/v2/customer/list").respond(200, json={"contacts": [], "total": 0})
        resource = ContactResource(_sync_transport())
        req = ContactListRequest(start_date="01/01/2024", end_date="12/31/2024")
        result = resource.list_contacts(business_id="123", page=0, size=25, order="asc", sortby="name", data=req)
        assert result is not None

    @respx.mock
    def test_get_details(self):
        respx.post(f"{BASE_URL}/v1/contact/details").respond(200, json={"contacts": []})
        resource = ContactResource(_sync_transport())
        req = ContactDetailsRequest(business_id=123, page=1, size=25)
        result = resource.get_details(tags="vip", customfields="field1", data=req)
        assert result is not None

    @respx.mock
    def test_contact_us(self):
        respx.post(f"{BASE_URL}/v1/contactUs/123").respond(200, json={"success": True})
        resource = ContactResource(_sync_transport())
        req = ContactUsRequest(customer_comment="Need help")
        result = resource.contact_us(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_opt_out_feed(self):
        respx.post(f"{BASE_URL}/v1/contact/123/update-feed").respond(200, json={"contacts": []})
        resource = ContactResource(_sync_transport())
        req = OptOutFeedRequest(start=0, end=100)
        result = resource.get_opt_out_feed(business_id="123", data=req)
        assert result is not None


class TestContactResourceAsync:
    @respx.mock
    async def test_save(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/saveCustomer").respond(200, json={"id": 1, "firstName": "John"})
        resource = AsyncContactResource(_async_transport())
        req = SaveContactRequest(first_name="John", last_name="Doe", email="john@test.com")
        result = await resource.save(business_id="123", data=req)
        assert isinstance(result, Contact)

    @respx.mock
    async def test_get(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/getCustomer").respond(200, json={"id": 2, "firstName": "Jane"})
        resource = AsyncContactResource(_async_transport())
        req = GetContactRequest(email="jane@test.com")
        result = await resource.get(business_id="123", data=req)
        assert isinstance(result, Contact)

    @respx.mock
    async def test_delete(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/external/deleteCustomer").respond(200, json={})
        resource = AsyncContactResource(_async_transport())
        req = DeleteContactRequest(id=999)
        await resource.delete(business_id="123", data=req)

    @respx.mock
    async def test_checkin(self):
        respx.post(f"{BASE_URL}/v1/customer/checkin").respond(200, json={"success": True})
        resource = AsyncContactResource(_async_transport())
        req = CheckinRequest(name="Steve", email_id="steve@test.com", phone="555-1234")
        result = await resource.checkin(bid="123", data=req)
        assert result is not None

    @respx.mock
    async def test_get_activity_log(self):
        respx.get(f"{BASE_URL}/v1/customer/history/cust-2").respond(200, json=[])
        resource = AsyncContactResource(_async_transport())
        result = await resource.get_activity_log(customer_id="cust-2")
        assert result is not None

    @respx.mock
    async def test_get_activity_log_with_params(self):
        respx.get(f"{BASE_URL}/v1/customer/history/cust-3").respond(200, json=[])
        resource = AsyncContactResource(_async_transport())
        result = await resource.get_activity_log(
            customer_id="cust-3",
            business_id="biz1",
            start_date="01/01/2024",
            end_date="12/31/2024",
        )
        assert result is not None

    @respx.mock
    async def test_delete_by_id(self):
        respx.delete(f"{BASE_URL}/v1/customer/id/888").respond(200, json={})
        resource = AsyncContactResource(_async_transport())
        await resource.delete_by_id(customer_id="888")

    @respx.mock
    async def test_change_permission(self):
        respx.post(f"{BASE_URL}/v1/customer-v2/change-permission").respond(200, json={"success": True})
        resource = AsyncContactResource(_async_transport())
        req = ChangePermissionRequest(permission="unsubscribe", email=["a@b.com"])
        result = await resource.change_permission(data=req)
        assert result is not None

    @respx.mock
    async def test_list_contacts(self):
        respx.post(f"{BASE_URL}/v2/customer/list").respond(200, json={"contacts": []})
        resource = AsyncContactResource(_async_transport())
        result = await resource.list_contacts(business_id="123", page=0, size=10)
        assert result is not None

    @respx.mock
    async def test_list_contacts_with_order_sortby(self):
        respx.post(f"{BASE_URL}/v2/customer/list").respond(200, json={"contacts": []})
        resource = AsyncContactResource(_async_transport())
        req = ContactListRequest(start_date="01/01/2024")
        result = await resource.list_contacts(business_id="123", page=0, size=25, order="asc", sortby="name", data=req)
        assert result is not None

    @respx.mock
    async def test_get_details(self):
        respx.post(f"{BASE_URL}/v1/contact/details").respond(200, json={"contacts": []})
        resource = AsyncContactResource(_async_transport())
        result = await resource.get_details()
        assert result is not None

    @respx.mock
    async def test_get_details_with_params(self):
        respx.post(f"{BASE_URL}/v1/contact/details").respond(200, json={"contacts": []})
        resource = AsyncContactResource(_async_transport())
        result = await resource.get_details(tags="vip", customfields="field1")
        assert result is not None

    @respx.mock
    async def test_contact_us(self):
        respx.post(f"{BASE_URL}/v1/contactUs/456").respond(200, json={"success": True})
        resource = AsyncContactResource(_async_transport())
        req = ContactUsRequest(customer_comment="Help")
        result = await resource.contact_us(business_id="456", data=req)
        assert result is not None

    @respx.mock
    async def test_get_opt_out_feed(self):
        respx.post(f"{BASE_URL}/v1/contact/456/update-feed").respond(200, json={"contacts": []})
        resource = AsyncContactResource(_async_transport())
        req = OptOutFeedRequest(start=0, end=50)
        result = await resource.get_opt_out_feed(business_id="456", data=req)
        assert result is not None
