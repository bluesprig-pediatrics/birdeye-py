from birdeye.models.webhook import CreateWebhookSubscriptionRequest, WebhookEvent


def test_webhook_event_from_api_response():
    data = {"eventName": "conversation.created", "description": "Triggered on new conversation"}
    event = WebhookEvent.model_validate(data)
    assert event.event_name == "conversation.created"


def test_webhook_event_serializes_to_camel():
    event = WebhookEvent(event_name="message.added")
    data = event.model_dump(by_alias=True, exclude_none=True)
    assert "eventName" in data
    assert "event_name" not in data


def test_create_webhook_subscription_request():
    req = CreateWebhookSubscriptionRequest(
        business_number="755009344",
        events=["conversation.created", "message.added"],
        endpoint="https://webhook.site/test",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumber"] == "755009344"
    assert len(data["events"]) == 2
