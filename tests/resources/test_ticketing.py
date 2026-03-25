import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.ticketing import (
    AddTicketCommentRequest,
    CreateTicketRequest,
    GetAllTicketsRequest,
    TicketUpdateMessage,
    UpdateTicketRequest,
)
from birdeye.resources.ticketing import AsyncTicketingResource, TicketingResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestTicketingResourceSync:
    @respx.mock
    def test_create_ticket(self):
        respx.put(f"{BASE_URL}/v1/ticket/biz-1/create-ticket").respond(200, json={"ticketId": "tkt-1"})
        resource = TicketingResource(_sync_transport())
        data = CreateTicketRequest(ticket_type="review", description="Issue with service")
        result = resource.create_ticket(business_number="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_add_comment(self):
        respx.post(f"{BASE_URL}/v1/ticket/biz-1/comment-activity").respond(200, json={"status": "ok"})
        resource = TicketingResource(_sync_transport())
        data = AddTicketCommentRequest(comment="Follow-up call done", ticket_id="tkt-1")
        result = resource.add_comment(business_number="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_get_all(self):
        respx.post(f"{BASE_URL}/v1/ticket/biz-1/get/all").respond(200, json={"tickets": [], "totalCount": 0})
        resource = TicketingResource(_sync_transport())
        data = GetAllTicketsRequest(ticket_statuses=["assigned", "new"])
        result = resource.get_all(business_number="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_update_ticket(self):
        respx.put(f"{BASE_URL}/v1/ticket/biz-1/update").respond(200, json={"updated": 1})
        resource = TicketingResource(_sync_transport())
        msgs = [TicketUpdateMessage(ticket_id="tkt-1", ticket_status="resolved")]
        data = UpdateTicketRequest(ticket_update_messages=msgs, user_email="admin@test.com")
        result = resource.update_ticket(business_number="biz-1", data=data)
        assert result is not None


    @respx.mock
    def test_get_all_with_params(self):
        respx.post(f"{BASE_URL}/v1/ticket/biz-1/get/all").respond(200, json={"tickets": []})
        resource = TicketingResource(_sync_transport())
        data = GetAllTicketsRequest(ticket_statuses=["new"])
        result = resource.get_all(
            business_number="biz-1", data=data, op="AND", sort_order="desc",
            count=10, s_index=0, sort_by="created", total_count=True
        )
        assert result is not None


class TestTicketingResourceAsync:
    @respx.mock
    async def test_create_ticket(self):
        respx.put(f"{BASE_URL}/v1/ticket/biz-2/create-ticket").respond(200, json={"ticketId": "tkt-2"})
        resource = AsyncTicketingResource(_async_transport())
        data = CreateTicketRequest(ticket_type="survey")
        result = await resource.create_ticket(business_number="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_add_comment(self):
        respx.post(f"{BASE_URL}/v1/ticket/biz-2/comment-activity").respond(200, json={"status": "ok"})
        resource = AsyncTicketingResource(_async_transport())
        data = AddTicketCommentRequest(comment="Async comment", ticket_id="tkt-2")
        result = await resource.add_comment(business_number="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_update_ticket(self):
        respx.put(f"{BASE_URL}/v1/ticket/biz-2/update").respond(200, json={"updated": 1})
        resource = AsyncTicketingResource(_async_transport())
        msgs = [TicketUpdateMessage(ticket_id="tkt-2", ticket_status="closed")]
        data = UpdateTicketRequest(ticket_update_messages=msgs)
        result = await resource.update_ticket(business_number="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_get_all(self):
        respx.post(f"{BASE_URL}/v1/ticket/biz-2/get/all").respond(200, json={"tickets": []})
        resource = AsyncTicketingResource(_async_transport())
        data = GetAllTicketsRequest()
        result = await resource.get_all(
            business_number="biz-2", data=data, op="OR", sort_order="asc",
            count=5, s_index=0, sort_by="updated", total_count=False
        )
        assert result is not None
