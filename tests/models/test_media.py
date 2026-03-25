from birdeye.models.media import (
    DeleteMediaRequest,
    Media,
    MediaItem,
    UploadMediaRequest,
)


def test_media_from_api_response():
    data = {
        "mediaId": "m123",
        "url": "https://example.com/photo.jpg",
        "mediaCategory": "TEAMS",
        "mediaFormat": "PHOTO",
    }
    media = Media.model_validate(data)
    assert media.media_id == "m123"
    assert media.media_category == "TEAMS"


def test_media_serializes_to_camel():
    media = Media(media_id="m1", url="http://test.com/img.jpg", media_category="INTERIOR")
    data = media.model_dump(by_alias=True, exclude_none=True)
    assert "mediaId" in data
    assert "mediaCategory" in data
    assert "media_id" not in data


def test_upload_media_request():
    req = UploadMediaRequest(
        media=[
            MediaItem(
                url="https://images.example.com/photo.jpg",
                media_category="TEAMS",
                description="Team photo",
                media_format="PHOTO",
            )
        ]
    )
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert len(data["media"]) == 1
    assert data["media"][0]["mediaCategory"] == "TEAMS"
    assert data["media"][0]["mediaFormat"] == "PHOTO"


def test_delete_media_request():
    req = DeleteMediaRequest(media_ids=["987654321123", "7654321123"])
    data = req.model_dump(by_alias=True, exclude_none=True)
    assert data["mediaIds"] == ["987654321123", "7654321123"]
