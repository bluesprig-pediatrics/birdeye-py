"""Models for Business API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class Business(BirdEyeModel):
    """A BirdEye business entity."""

    business_id: str | None = None
    name: str | None = None
    phone: str | None = None
    address: str | None = None
    address2: str | None = None
    city: str | None = None
    state: str | None = None
    zip: str | None = None
    country_code: str | None = None
    website: str | None = None
    email_id: str | None = None
    type: str | None = None
    status: str | None = None


class CreateBusinessRequest(BirdEyeModel):
    """Request body for creating a business."""

    business_name: str
    zip: str
    type: str
    phone: str
    country_code: str | None = None


class UpdateBusinessRequest(BirdEyeModel):
    """Request body for updating a business."""

    name: str | None = None
    phone: str | None = None
    address: str | None = None
    city: str | None = None
    state: str | None = None
    zip: str | None = None
    website: str | None = None
    email_id: str | None = None


class BusinessSearchRequest(BirdEyeModel):
    """Request body for searching businesses."""

    search_str: str
    page_size: int = 25
    start_index: int = 0
    sort_by: str | None = None
    sort_order: str | None = None


class BusinessSearchResult(BirdEyeModel):
    """Paginated business search results."""

    items: list[Business] = []
    total_count: int = 0
    start_index: int = 0
    count: int = 0


class ProfileTab(BirdEyeModel):
    """A public profile tab configuration."""

    tab_type: str
    label: str
    show_on_profile: int = 0
    show_on_website: int = 0
    show_on_facebook: int = 0
    url: str | None = None


class HierarchyMapping(BirdEyeModel):
    """Hierarchy mapping data (fields are dynamic key-value pairs)."""

    pass


class ImpressionsRequest(BirdEyeModel):
    """Request body for getting Birdeye impressions."""

    business_numbers: list[int]
    start_date: str
    end_date: str
    limit: int = 5
    order: str = "desc"
    sortby: str = "location"
    start_index: int = 0
