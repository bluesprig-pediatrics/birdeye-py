import respx

from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.models.media import (
    DeleteMediaRequest,
    MediaItem,
    UpdateMediaRequest,
    UploadMediaRequest,
)
from birdeye.resources.media import AsyncMediaResource, MediaResource

BASE_URL = "https://api.birdeye.com/resources"


def _sync_transport() -> SyncTransport:
    return SyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


def _async_transport() -> AsyncTransport:
    return AsyncTransport(api_key="test-key", base_url=BASE_URL, timeout=10.0, max_retries=0)


class TestMediaResourceSync:
    @respx.mock
    def test_upload(self):
        respx.post(f"{BASE_URL}/v1/business/123/upload/media").respond(200, json={"mediaIds": ["m1", "m2"]})
        resource = MediaResource(_sync_transport())
        req = UploadMediaRequest(
            media=[MediaItem(url="https://example.com/photo.jpg", media_category="TEAMS", media_format="PHOTO")]
        )
        result = resource.upload(business_number="123", data=req)
        assert result is not None

    @respx.mock
    def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/123/media/get").respond(
            200, json=[{"mediaId": "m1", "url": "https://example.com/photo.jpg"}]
        )
        resource = MediaResource(_sync_transport())
        result = resource.get(business_number="123")
        assert result is not None

    @respx.mock
    def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/123/update/media/m1").respond(200, json={"mediaId": "m1", "mediaCategory": "INTERIOR"})
        resource = MediaResource(_sync_transport())
        req = UpdateMediaRequest(media_category="INTERIOR")
        result = resource.update(business_number="123", media_id="m1", data=req)
        assert result is not None

    @respx.mock
    def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/123/media/delete").respond(200, json={})
        resource = MediaResource(_sync_transport())
        req = DeleteMediaRequest(media_ids=["m1", "m2"])
        resource.delete(business_number="123", data=req)


class TestMediaResourceAsync:
    @respx.mock
    async def test_get(self):
        respx.get(f"{BASE_URL}/v1/business/456/media/get").respond(200, json=[{"mediaId": "m5"}])
        resource = AsyncMediaResource(_async_transport())
        result = await resource.get(business_number="456")
        assert result is not None

    @respx.mock
    async def test_upload(self):
        respx.post(f"{BASE_URL}/v1/business/456/upload/media").respond(200, json={"mediaIds": ["m10"]})
        resource = AsyncMediaResource(_async_transport())
        req = UploadMediaRequest(media=[MediaItem(url="https://example.com/img.jpg", media_category="EXTERIOR")])
        result = await resource.upload(business_number="456", data=req)
        assert result is not None

    @respx.mock
    async def test_update(self):
        respx.put(f"{BASE_URL}/v1/business/456/update/media/m10").respond(200, json={})
        resource = AsyncMediaResource(_async_transport())
        req = UpdateMediaRequest(media_category="EXTERIOR")
        result = await resource.update(business_number="456", media_id="m10", data=req)
        assert result is not None

    @respx.mock
    async def test_delete(self):
        respx.delete(f"{BASE_URL}/v1/business/456/media/delete").respond(200, json={})
        resource = AsyncMediaResource(_async_transport())
        req = DeleteMediaRequest(media_ids=["m10"])
        await resource.delete(business_number="456", data=req)
