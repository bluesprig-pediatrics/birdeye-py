from birdeye.models.subscription import (
    CreateSubscriptionRequest,
    Subscription,
    SubscriptionAuth,
)


def test_subscription_from_api_response():
    data = {"subscriptionId": "sub-123", "eventName": "REVIEW_POSTED", "status": "active"}
    sub = Subscription.model_validate(data)
    assert sub.subscription_id == "sub-123"
    assert sub.event_name == "REVIEW_POSTED"


def test_subscription_serializes_to_camel():
    sub = Subscription(subscription_id="sub-1", event_name="REVIEW_POSTED")
    data = sub.model_dump(by_alias=True, exclude_none=True)
    assert "subscriptionId" in data
    assert "subscription_id" not in data


def test_create_subscription_request():
    req = CreateSubscriptionRequest(
        webhook_url="https://webhook.site/test",
        event_name="APPOINTMENT_BOOKED",
        auth=SubscriptionAuth(username="user", password="pass"),
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["webhookUrl"] == "https://webhook.site/test"
    assert data["eventName"] == "APPOINTMENT_BOOKED"
    assert data["auth"]["username"] == "user"
