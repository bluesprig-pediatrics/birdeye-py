"""Models for Contact API endpoints."""

from __future__ import annotations

from typing import Any

from birdeye.models._base import BirdEyeModel


class ContactCustomField(BirdEyeModel):
    """A custom field on a contact."""

    field_name: str | None = None
    type: str | None = None
    field_value: str | None = None


class Contact(BirdEyeModel):
    """A BirdEye contact entity."""

    id: int | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    country_code: str | None = None
    email_optin: bool | None = None
    sms_optin: bool | None = None
    blocked: bool | None = None
    business_ids: list[int] | None = None
    tags: list[str] | None = None
    custom_fields: list[ContactCustomField] | None = None
    external_id: str | None = None


class SaveContactRequest(BirdEyeModel):
    """Request body for creating or updating a contact."""

    id: int | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    country_code: str | None = None
    email_optin: bool | None = None
    sms_optin: bool | None = None
    blocked: bool | None = None
    business_ids: list[int] | None = None
    tags: list[str] | None = None
    custom_fields: list[ContactCustomField] | None = None
    external_id: str | None = None


class GetContactRequest(BirdEyeModel):
    """Request body for getting a contact."""

    id: int | None = None
    cid: int | None = None
    email: str | None = None
    phone: str | None = None


class DeleteContactRequest(BirdEyeModel):
    """Request body for deleting a contact."""

    id: int | None = None
    business_ids: list[int] | None = None


class EmployeeRef(BirdEyeModel):
    """Employee reference for checkin."""

    email_id: str | None = None


class CheckinRequest(BirdEyeModel):
    """Request body for customer checkin."""

    name: str | None = None
    email_id: str | None = None
    phone: str | None = None
    sms_enabled: int | None = None
    additional_params: dict[str, Any] | None = None
    employees: list[EmployeeRef] | None = None
    external_id: str | None = None


class ChangePermissionRequest(BirdEyeModel):
    """Request body for subscribing/unsubscribing a customer."""

    permission: str
    email: list[str] | None = None
    phone: list[str] | None = None
    account_number: int | None = None


class ContactListRequest(BirdEyeModel):
    """Request body for listing contacts."""

    start_date: str | None = None
    end_date: str | None = None


class ContactDetailsRequest(BirdEyeModel):
    """Request body for getting customer/lead list."""

    sources: list[str] | None = None
    start_date_utc: str | None = None
    end_date_utc: str | None = None
    contact_type: str | None = None
    business_id: int | None = None
    page: int | None = None
    size: int | None = None


class ContactUsCustomer(BirdEyeModel):
    """Customer info for contact us request."""

    name: str | None = None
    email_id: str | None = None
    phone: str | None = None


class ContactUsRequest(BirdEyeModel):
    """Request body for contact us."""

    customer_comment: str | None = None
    customer: ContactUsCustomer | None = None
    additional_params: dict[str, Any] | None = None


class OptOutFeedRequest(BirdEyeModel):
    """Request body for getting opt-out contact data."""

    end: int | None = None
    start: int | None = None
    subscription_status: list[str] | None = None


# Contact V2 preferences models
class ContactPreferences(BirdEyeModel):
    """Email or SMS preferences for a contact."""

    marketing_optin: bool | None = None
    feedback_optin: bool | None = None
    service_optin: bool | None = None


class UpsertContactV2Request(BirdEyeModel):
    """Request body for upserting a contact (V2 with preferences)."""

    id: int | None = None
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    country_code: str | None = None
    sms_optin: bool | None = None
    blocked: bool | None = None
    business_ids: list[int] | None = None
    tags: list[str] | None = None
    custom_fields: list[ContactCustomField] | None = None
    external_id: str | None = None
    email_preferences: ContactPreferences | None = None
    sms_preferences: ContactPreferences | None = None


class CheckinV2Request(BirdEyeModel):
    """Request body for customer checkin (V2 with preferences)."""

    name: str | None = None
    email_id: str | None = None
    phone: str | None = None
    sms_enabled: int | None = None
    additional_params: dict[str, Any] | None = None
    employees: list[EmployeeRef] | None = None
    external_id: str | None = None
    email_preferences: ContactPreferences | None = None
    sms_preferences: ContactPreferences | None = None
