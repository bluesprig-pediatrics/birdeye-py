"""Models for Employee API endpoints."""

from __future__ import annotations

from birdeye.models._base import BirdEyeModel


class Employee(BirdEyeModel):
    """A BirdEye employee entity."""

    employee_id: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    email_id: str | None = None
    phone: str | None = None
    status: str | None = None
