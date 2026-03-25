import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.subscription import CreateSubscriptionRequest
from birdeye.resources.subscription import (
    AsyncSubscriptionResource,
    SubscriptionResource,
)

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestSubscriptionResourceSync:
    @respx.mock
    def test_subscribe(self):
        respx.post(f"{BASE_URL}/v1/subscriptions/subscribe").respond(200, json={"subscriptionId": "sub-123"})
        resource = SubscriptionResource(_sync_transport())
        data = CreateSubscriptionRequest(
            webhook_url="https://webhook.site/test",
            event_name="APPOINTMENT_BOOKED",
        )
        result = resource.subscribe(business_id="biz-1", data=data)
        assert result is not None

    @respx.mock
    def test_unsubscribe(self):
        respx.get(f"{BASE_URL}/v1/subscriptions/unsubscribe/sub-123").respond(200, json={"status": "ok"})
        resource = SubscriptionResource(_sync_transport())
        result = resource.unsubscribe(subscription_id="sub-123", business_id="biz-1")
        assert result is not None


class TestSubscriptionResourceAsync:
    @respx.mock
    async def test_subscribe(self):
        respx.post(f"{BASE_URL}/v1/subscriptions/subscribe").respond(200, json={"subscriptionId": "sub-456"})
        resource = AsyncSubscriptionResource(_async_transport())
        data = CreateSubscriptionRequest(webhook_url="https://webhook.site/test", event_name="REVIEW_POSTED")
        result = await resource.subscribe(business_id="biz-2", data=data)
        assert result is not None

    @respx.mock
    async def test_unsubscribe(self):
        respx.get(f"{BASE_URL}/v1/subscriptions/unsubscribe/sub-456").respond(200, json={"status": "ok"})
        resource = AsyncSubscriptionResource(_async_transport())
        result = await resource.unsubscribe(subscription_id="sub-456", business_id="biz-2")
        assert result is not None
