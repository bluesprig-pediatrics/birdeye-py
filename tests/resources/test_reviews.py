import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.reviews import ReviewsResult
from birdeye.resources.reviews import AsyncReviewsResource, ReviewsResource


BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestReviewsResourceSync:
    @respx.mock
    def test_get_reviews(self):
        respx.post(f"{BASE_URL}/v1/review/businessId/123").respond(
            200, json={"reviews": [{"reviewId": "r1", "rating": 5}], "totalCount": 1}
        )
        resource = ReviewsResource(_sync_transport())
        result = resource.get_reviews(business_id="123")
        assert isinstance(result, ReviewsResult)
        assert result.total_count == 1

    @respx.mock
    def test_get_summary(self):
        respx.get(f"{BASE_URL}/v1/review/businessid/123/summary").respond(
            200, json={"averageRating": 4.5, "totalReviews": 100}
        )
        resource = ReviewsResource(_sync_transport())
        result = resource.get_summary(business_id="123")
        assert result is not None

    @respx.mock
    def test_create_tags(self):
        from birdeye.models.reviews import CreateTagsRequest

        respx.post(f"{BASE_URL}/v1/tag").respond(200, json={"success": True})
        resource = ReviewsResource(_sync_transport())
        req = CreateTagsRequest(tags=["positive", "spam"])
        result = resource.create_tags(business_id="123", data=req)
        assert result is not None

    @respx.mock
    def test_delete_tag(self):
        respx.delete(f"{BASE_URL}/v1/tag/positive").respond(200, json={})
        resource = ReviewsResource(_sync_transport())
        resource.delete_tag(business_id="123", tagname="positive")

    @respx.mock
    def test_get_all_tags(self):
        respx.get(f"{BASE_URL}/v1/tag/all").respond(200, json=["positive", "spam"])
        resource = ReviewsResource(_sync_transport())
        result = resource.get_all_tags(business_id="123")
        assert result is not None


class TestReviewsResourceAsync:
    @respx.mock
    async def test_get_reviews(self):
        respx.post(f"{BASE_URL}/v1/review/businessId/456").respond(
            200, json={"reviews": [], "totalCount": 0}
        )
        resource = AsyncReviewsResource(_async_transport())
        result = await resource.get_reviews(business_id="456")
        assert isinstance(result, ReviewsResult)
