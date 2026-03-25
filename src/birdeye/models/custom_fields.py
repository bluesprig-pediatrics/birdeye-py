"""Models for Custom Fields API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class CustomField(BirdEyeModel):
    """A BirdEye custom field entity."""

    field_id: int | None = None
    field_name: str | None = None
    field_description: str | None = None
    type: str | None = None
    default_value: str | None = None
    drop_down_options: list[str] | None = None
    filterable: str | None = None
    is_hidden: str | None = None


class CreateCustomFieldRequest(BirdEyeModel):
    """Request body for creating a custom field."""

    field_name: str
    type: str
    field_description: str | None = None
    default_value: str | None = None
    drop_down_options: list[str] | None = None
    filterable: str | None = None


class UpdateCustomFieldRequest(BirdEyeModel):
    """Request body for updating a custom field."""

    field_description: str | None = None
    default_value: str | None = None
    drop_down_options: list[str] | None = None
    filterable: str | None = None
    is_hidden: str | None = None


class CustomFieldListRequest(BirdEyeModel):
    """Request body for listing custom fields."""

    page: int = 0
    size: int = 50
    search_str: str | None = None
    sort_by: str | None = None
    order_by: str | None = None


class AssociateCustomFieldRequest(BirdEyeModel):
    """Request body for associating a custom field with a business."""

    business_number: int
    field_id: int
    field_value: str | None = None


class CreateCustomCardRequest(BirdEyeModel):
    """Request body for creating a custom card."""

    title: str
    description: str | None = None
    image_url: str | None = None
    click_url: str | None = None
    image_position: int | None = None
    is_pin_on_top: int | None = None
    is_visible: int | None = None
