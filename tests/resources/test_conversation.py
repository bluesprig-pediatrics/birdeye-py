import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.conversation import ConversationContact, ListConversationsRequest
from birdeye.resources.conversation import AsyncConversationResource, ConversationResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestConversationResourceSync:
    @respx.mock
    def test_list_conversations(self):
        respx.post(f"{BASE_URL}/v1/messenger/export").respond(
            200,
            json={
                "conversations": [
                    {"conversationId": "c1", "businessNumber": "755009344"},
                    {"conversationId": "c2", "businessNumber": "755009344"},
                ],
                "total": 2,
            },
        )
        resource = ConversationResource(_sync_transport())
        req = ListConversationsRequest(
            business_number="755009344",
            start_date="04/06/2020",
            end_date="05/30/2020",
            offset="0",
            size="100",
        )
        result = resource.list_conversations(data=req)
        assert result is not None
        assert result["total"] == 2

    @respx.mock
    def test_list_conversations_with_contact_filter(self):
        respx.post(f"{BASE_URL}/v1/messenger/export").respond(
            200, json={"conversations": [], "total": 0}
        )
        resource = ConversationResource(_sync_transport())
        req = ListConversationsRequest(
            business_number="755009344",
            start_date="04/06/2020",
            end_date="05/30/2020",
            contact=ConversationContact(phone="(650)492-3456", email="abc@test.com"),
            exclude_campaign_messages=1,
        )
        result = resource.list_conversations(data=req)
        assert result is not None


class TestConversationResourceAsync:
    @respx.mock
    async def test_list_conversations(self):
        respx.post(f"{BASE_URL}/v1/messenger/export").respond(
            200, json={"conversations": [], "total": 0}
        )
        resource = AsyncConversationResource(_async_transport())
        req = ListConversationsRequest(business_number="755009344")
        result = await resource.list_conversations(data=req)
        assert result is not None
