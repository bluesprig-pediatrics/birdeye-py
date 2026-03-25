from birdeye.models.ticketing import (
    AddTicketCommentRequest,
    CreateTicketRequest,
    GetAllTicketsRequest,
    TicketCustomer,
    TicketUpdateMessage,
    UpdateTicketRequest,
)


def test_create_ticket_request():
    customer = TicketCustomer(email_id="test@example.com", first_name="John", last_name="Doe")
    req = CreateTicketRequest(
        ticket_type="review",
        assigned_to="agent@example.com",
        customer=customer,
        description="Issue with service",
        source_type="internal",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["ticketType"] == "review"
    assert data["assignedTo"] == "agent@example.com"
    assert data["customer"]["emailId"] == "test@example.com"


def test_update_ticket_request_camel():
    msgs = [TicketUpdateMessage(ticket_id="tkt-1", ticket_status="resolved", assigned_to="agent@test.com")]
    req = UpdateTicketRequest(ticket_update_messages=msgs, user_email="admin@test.com")
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "ticketUpdateMessages" in data
    assert "ticket_update_messages" not in data
    assert data["ticketUpdateMessages"][0]["ticketId"] == "tkt-1"


def test_get_all_tickets_request():
    req = GetAllTicketsRequest(
        ticket_statuses=["assigned", "new"],
        ticket_types=["review", "survey"],
        from_date=1581230064000,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "ticketStatuses" in data
    assert "ticketTypes" in data
    assert data["fromDate"] == 1581230064000
