import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.reviews import (
    CreateTagsRequest,
    GetReviewsRequest,
    RemoveAllTagsRequest,
    ReviewReplyRequest,
    ReviewsResult,
    TagFilterRequest,
)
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
        respx.get(f"{BASE_URL}/v1/review/businessid/123/summary").respond(200, json={"averageRating": 4.5, "totalReviews": 100})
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


    @respx.mock
    def test_reply(self):
        respx.put(f"{BASE_URL}/v1/review/reply/business/biz-1/review/r1").respond(200, json={"success": True})
        resource = ReviewsResource(_sync_transport())
        req = ReviewReplyRequest(response="Thank you for your review!")
        result = resource.reply(business_number="biz-1", review_id="r1", data=req)
        assert result is not None

    @respx.mock
    def test_assign_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/add/review").respond(200, json={"success": True})
        resource = ReviewsResource(_sync_transport())
        req = TagFilterRequest(review_ids=["r1", "r2"])
        result = resource.assign_tags(bid="123", tag="positive", data=req)
        assert result is not None

    @respx.mock
    def test_remove_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/remove/review").respond(200, json={"success": True})
        resource = ReviewsResource(_sync_transport())
        req = TagFilterRequest(review_ids=["r1"])
        result = resource.remove_tags(bid="123", tag="spam", data=req)
        assert result is not None

    @respx.mock
    def test_remove_all_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/remove/all/review").respond(200, json={"success": True})
        resource = ReviewsResource(_sync_transport())
        req = RemoveAllTagsRequest(tags=["spam"])
        result = resource.remove_all_tags(bid="123", data=req)
        assert result is not None

    @respx.mock
    def test_get_reviews_with_params(self):
        respx.post(f"{BASE_URL}/v1/review/businessId/123").respond(200, json={"reviews": [], "totalCount": 0})
        resource = ReviewsResource(_sync_transport())
        req = GetReviewsRequest(sources=["google"], ratings=[4, 5])
        result = resource.get_reviews(business_id="123", sindex=0, count=25, include_non_aggregated=True, data=req)
        assert isinstance(result, ReviewsResult)

    @respx.mock
    def test_get_summary_with_statuses(self):
        respx.get(f"{BASE_URL}/v1/review/businessid/123/summary").respond(200, json={"averageRating": 4.5})
        resource = ReviewsResource(_sync_transport())
        result = resource.get_summary(business_id="123", statuses="active,pending")
        assert result is not None


class TestReviewsResourceAsync:
    @respx.mock
    async def test_get_reviews(self):
        respx.post(f"{BASE_URL}/v1/review/businessId/456").respond(200, json={"reviews": [], "totalCount": 0})
        resource = AsyncReviewsResource(_async_transport())
        result = await resource.get_reviews(business_id="456")
        assert isinstance(result, ReviewsResult)

    @respx.mock
    async def test_get_reviews_with_params(self):
        respx.post(f"{BASE_URL}/v1/review/businessId/456").respond(200, json={"reviews": [], "totalCount": 0})
        resource = AsyncReviewsResource(_async_transport())
        req = GetReviewsRequest(sources=["yelp"])
        result = await resource.get_reviews(business_id="456", sindex=0, count=10, include_non_aggregated=False, data=req)
        assert isinstance(result, ReviewsResult)

    @respx.mock
    async def test_get_summary(self):
        respx.get(f"{BASE_URL}/v1/review/businessid/456/summary").respond(200, json={"averageRating": 4.2})
        resource = AsyncReviewsResource(_async_transport())
        result = await resource.get_summary(business_id="456", statuses="active")
        assert result is not None

    @respx.mock
    async def test_reply(self):
        respx.put(f"{BASE_URL}/v1/review/reply/business/biz-2/review/r2").respond(200, json={})
        resource = AsyncReviewsResource(_async_transport())
        req = ReviewReplyRequest(response="Thanks!")
        result = await resource.reply(business_number="biz-2", review_id="r2", data=req)
        assert result is not None

    @respx.mock
    async def test_create_tags(self):
        respx.post(f"{BASE_URL}/v1/tag").respond(200, json={"success": True})
        resource = AsyncReviewsResource(_async_transport())
        req = CreateTagsRequest(tags=["vip", "loyal"])
        result = await resource.create_tags(business_id="456", data=req)
        assert result is not None

    @respx.mock
    async def test_delete_tag(self):
        respx.delete(f"{BASE_URL}/v1/tag/spam").respond(200, json={})
        resource = AsyncReviewsResource(_async_transport())
        await resource.delete_tag(business_id="456", tagname="spam")

    @respx.mock
    async def test_get_all_tags(self):
        respx.get(f"{BASE_URL}/v1/tag/all").respond(200, json=["vip", "loyal"])
        resource = AsyncReviewsResource(_async_transport())
        result = await resource.get_all_tags(business_id="456")
        assert result is not None

    @respx.mock
    async def test_assign_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/add/review").respond(200, json={})
        resource = AsyncReviewsResource(_async_transport())
        req = TagFilterRequest(review_ids=["r3"])
        result = await resource.assign_tags(bid="456", tag="positive", data=req)
        assert result is not None

    @respx.mock
    async def test_remove_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/remove/review").respond(200, json={})
        resource = AsyncReviewsResource(_async_transport())
        req = TagFilterRequest(review_ids=["r3"])
        result = await resource.remove_tags(bid="456", tag="negative", data=req)
        assert result is not None

    @respx.mock
    async def test_remove_all_tags(self):
        respx.post(f"{BASE_URL}/v1/tag/remove/all/review").respond(200, json={})
        resource = AsyncReviewsResource(_async_transport())
        req = RemoveAllTagsRequest(tags=["all_tags"])
        result = await resource.remove_all_tags(bid="456", data=req)
        assert result is not None
