"""Models for FAQ API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class FAQGetAllRequest(BirdEyeModel):
    """Request body for getting all QnA."""

    business_numbers: list[int] | None = None
