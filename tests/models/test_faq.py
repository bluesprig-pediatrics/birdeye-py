from birdeye.models.faq import FAQGetAllRequest


def test_faq_get_all_request():
    req = FAQGetAllRequest(business_numbers=[175009059995828, 169028735563867])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "businessNumbers" in data
    assert len(data["businessNumbers"]) == 2


def test_faq_get_all_request_camel():
    req = FAQGetAllRequest(business_numbers=[123])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert "businessNumbers" in data
    assert "business_numbers" not in data
