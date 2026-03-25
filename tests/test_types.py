from birdeye._types import HttpMethod, SortOrder


def test_http_methods():
    assert HttpMethod.GET == "GET"
    assert HttpMethod.POST == "POST"
    assert HttpMethod.PUT == "PUT"
    assert HttpMethod.DELETE == "DELETE"


def test_sort_order():
    assert SortOrder.ASC == "ASC"
    assert SortOrder.DESC == "DESC"
