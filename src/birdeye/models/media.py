"""Models for Business Media API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class MediaItem(BirdEyeModel):
    """A media item to upload."""

    url: str
    media_category: str | None = None
    description: str | None = None
    media_format: str | None = None


class Media(BirdEyeModel):
    """A BirdEye media entity."""

    media_id: str | None = None
    url: str | None = None
    media_category: str | None = None
    media_format: str | None = None
    description: str | None = None
    status: str | None = None


class UploadMediaRequest(BirdEyeModel):
    """Request body for uploading media."""

    media: list[MediaItem]


class UpdateMediaRequest(BirdEyeModel):
    """Request body for updating media."""

    media_category: str | None = None
    description: str | None = None


class DeleteMediaRequest(BirdEyeModel):
    """Request body for deleting media."""

    media_ids: list[str]
