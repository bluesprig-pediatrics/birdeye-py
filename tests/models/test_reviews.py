from birdeye.models.reviews import (
    CreateTagsRequest,
    GetReviewsRequest,
    Review,
    ReviewReplyRequest,
    ReviewsResult,
)


def test_review_from_api_response():
    data = {
        "reviewId": "r123",
        "businessId": "b456",
        "rating": 5,
        "comments": "Great service!",
        "source": "google",
    }
    review = Review.model_validate(data)
    assert review.review_id == "r123"
    assert review.rating == 5
    assert review.source == "google"


def test_review_serializes_to_camel():
    review = Review(review_id="r1", rating=4, source="google")
    data = review.model_dump(by_alias=True, exclude_none=True)
    assert "reviewId" in data
    assert "review_id" not in data


def test_reviews_result():
    data = {
        "reviews": [{"reviewId": "r1", "rating": 5}],
        "totalCount": 1,
    }
    result = ReviewsResult.model_validate(data)
    assert result.total_count == 1
    assert len(result.reviews) == 1
    assert result.reviews[0].review_id == "r1"


def test_get_reviews_request():
    req = GetReviewsRequest(
        sources=["google", "citysearch"],
        ratings=[4, 5],
        search_str="great",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["sources"] == ["google", "citysearch"]
    assert data["searchStr"] == "great"


def test_review_reply_request():
    req = ReviewReplyRequest(response="Thank you!", is_private_response=False)
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["response"] == "Thank you!"
    assert data["isPrivateResponse"] is False


def test_create_tags_request():
    req = CreateTagsRequest(tags=["positive", "spam"])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["tags"] == ["positive", "spam"]
