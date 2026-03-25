from birdeye.models.aggregation import AddAggregationLinkRequest, AggregationSource


def test_aggregation_source_from_api_response():
    data = {
        "aggregationId": "agg1",
        "sourceAlias": "citysearch",
        "url": "http://www.citysearch.com/biz/test",
        "status": "active",
    }
    source = AggregationSource.model_validate(data)
    assert source.aggregation_id == "agg1"
    assert source.source_alias == "citysearch"


def test_aggregation_source_serializes_to_camel():
    source = AggregationSource(aggregation_id="a1", source_alias="google", url="http://g.com")
    data = source.model_dump(by_alias=True, exclude_none=True)
    assert "aggregationId" in data
    assert "sourceAlias" in data
    assert "aggregation_id" not in data


def test_add_aggregation_link_request():
    req = AddAggregationLinkRequest(
        source_alias="citysearch",
        url="http://www.citysearch.com/biz/test",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["sourceAlias"] == "citysearch"
    assert data["url"] == "http://www.citysearch.com/biz/test"
