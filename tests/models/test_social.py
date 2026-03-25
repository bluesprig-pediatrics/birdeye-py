from birdeye.models.social import (
    DeleteSocialPostRequest,
    EditScheduledPostRequest,
    ScheduleSocialPostRequest,
    SocialMedia,
    SocialPerformanceReportRequest,
)


def test_schedule_social_post_request():
    req = ScheduleSocialPostRequest(
        text="Check out our latest collection",
        social_site="GOOGLEMYBUSINESS",
        sub_business_numbers=[123456780, 123456781],
        schedule_timestamp=1677759962528,
        media=[SocialMedia(type="IMAGE", media_url="https://example.com/img.png")],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["text"] == "Check out our latest collection"
    assert data["socialSite"] == "GOOGLEMYBUSINESS"
    assert data["subBusinessNumbers"] == [123456780, 123456781]
    assert data["media"][0]["mediaUrl"] == "https://example.com/img.png"


def test_edit_scheduled_post_request():
    req = EditScheduledPostRequest(
        tracking_id="4ece211b82162d1101d2d82a24876a92",
        text="Updated text",
        social_site="GOOGLEMYBUSINESS",
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["trackingId"] == "4ece211b82162d1101d2d82a24876a92"
    assert data["text"] == "Updated text"


def test_delete_social_post_request():
    req = DeleteSocialPostRequest(
        tracking_id="abc123",
        sub_business_numbers=[123456780],
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["trackingId"] == "abc123"
    assert data["subBusinessNumbers"] == [123456780]


def test_social_performance_report_request():
    req = SocialPerformanceReportRequest(
        start_date="02/03/2021",
        end_date="02/10/2026",
        source_names=["Instagram", "Facebook"],
        page=1,
        size=50,
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["startDate"] == "02/03/2021"
    assert data["sourceNames"] == ["Instagram", "Facebook"]
    assert data["page"] == 1
