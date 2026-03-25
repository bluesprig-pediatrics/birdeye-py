import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.webhook import CreateWebhookSubscriptionRequest
from birdeye.resources.webhook import AsyncWebhookResource, WebhookResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestWebhookResourceSync:
    @respx.mock
    def test_list_events(self):
        respx.get(f"{BASE_URL}/v1/messenger/webhook/event").respond(200, json=[{"eventName": "conversation.created"}])
        resource = WebhookResource(_sync_transport())
        result = resource.list_events()
        assert result is not None

    @respx.mock
    def test_create_subscription(self):
        respx.post(f"{BASE_URL}/v1/messenger/subscribe/webhook/event").respond(200, json={"status": "ok"})
        resource = WebhookResource(_sync_transport())
        data = CreateWebhookSubscriptionRequest(
            business_number="755009344",
            events=["conversation.created", "message.added"],
            endpoint="https://webhook.site/test",
        )
        result = resource.create_subscription(data=data)
        assert result is not None


class TestWebhookResourceAsync:
    @respx.mock
    async def test_list_events(self):
        respx.get(f"{BASE_URL}/v1/messenger/webhook/event").respond(200, json=[{"eventName": "message.added"}])
        resource = AsyncWebhookResource(_async_transport())
        result = await resource.list_events()
        assert result is not None

    @respx.mock
    async def test_create_subscription(self):
        respx.post(f"{BASE_URL}/v1/messenger/subscribe/webhook/event").respond(200, json={"status": "ok"})
        resource = AsyncWebhookResource(_async_transport())
        data = CreateWebhookSubscriptionRequest(
            business_number="755009344",
            events=["message.added"],
            endpoint="https://webhook.site/async-test",
        )
        result = await resource.create_subscription(data=data)
        assert result is not None
