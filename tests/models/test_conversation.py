from birdeye.models.conversation import (
    Conversation,
    ConversationContact,
    ListConversationsRequest,
)


def test_conversation_from_api_response():
    data = {
        "conversationId": "c123",
        "businessNumber": "755009344",
        "customerName": "John Doe",
        "customerPhone": "(650)492-3456",
        "status": "open",
    }
    conv = Conversation.model_validate(data)
    assert conv.conversation_id == "c123"
    assert conv.business_number == "755009344"
    assert conv.customer_name == "John Doe"


def test_conversation_serializes_to_camel():
    conv = Conversation(conversation_id="c1", business_number="123", status="closed")
    data = conv.model_dump(by_alias=True, exclude_none=True)
    assert "conversationId" in data
    assert "businessNumber" in data
    assert "conversation_id" not in data


def test_list_conversations_request():
    req = ListConversationsRequest(
        business_number="755009344",
        start_date="04/06/2020",
        end_date="05/30/2020",
        offset="0",
        size="100",
        contact=ConversationContact(phone="(650)492-3456", email="abc@test.com"),
        exclude_campaign_messages=1,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["businessNumber"] == "755009344"
    assert data["startDate"] == "04/06/2020"
    assert data["contact"]["phone"] == "(650)492-3456"
    assert data["excludeCampaignMessages"] == 1
