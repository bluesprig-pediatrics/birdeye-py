"""User API resource (5 endpoints)."""

from __future__ import annotations

from typing import Any

from birdeye.models.user import CreateUserRequest, UpdateUserRequest, User
from birdeye.resources._base import AsyncResource, SyncResource


class UserResource(SyncResource):
    """Synchronous user operations."""

    def create(self, *, data: CreateUserRequest) -> User:
        """Create a new user account."""
        return User.model_validate(
            self._post(
                "/v1/user/signup/v2",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    def update(self, *, user_email_id: str, ent_user: str | None = None, data: UpdateUserRequest | None = None) -> Any:
        """Update an existing user account."""
        params: dict[str, Any] = {"userEmailId": user_email_id}
        if ent_user:
            params["entUser"] = ent_user
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return self._put("/v1/user/updateUser", params=params, json=body or None)

    def delete(self, *, bid: str, email: str) -> None:
        """Delete a user from a business."""
        self._delete("/v1/user/remove", params={"bid": bid, "email": email})

    def forgot_password(self, *, email: str) -> Any:
        """Send a forgot password email to a user."""
        return self._post("/v1/user/forgotpassword", params={"email": email})

    def get(self, *, email: str) -> User:
        """Get a user by email address."""
        return User.model_validate(self._get("/v1/user/details", params={"email": email}))


class AsyncUserResource(AsyncResource):
    """Asynchronous user operations."""

    async def create(self, *, data: CreateUserRequest) -> User:
        """Create a new user account."""
        return User.model_validate(
            await self._post(
                "/v1/user/signup/v2",
                json=data.model_dump(by_alias=True, exclude_none=True),
            )
        )

    async def update(self, *, user_email_id: str, ent_user: str | None = None, data: UpdateUserRequest | None = None) -> Any:
        """Update an existing user account."""
        params: dict[str, Any] = {"userEmailId": user_email_id}
        if ent_user:
            params["entUser"] = ent_user
        body = data.model_dump(by_alias=True, exclude_none=True) if data else {}
        return await self._put("/v1/user/updateUser", params=params, json=body or None)

    async def delete(self, *, bid: str, email: str) -> None:
        """Delete a user from a business."""
        await self._delete("/v1/user/remove", params={"bid": bid, "email": email})

    async def forgot_password(self, *, email: str) -> Any:
        """Send a forgot password email to a user."""
        return await self._post("/v1/user/forgotpassword", params={"email": email})

    async def get(self, *, email: str) -> User:
        """Get a user by email address."""
        return User.model_validate(await self._get("/v1/user/details", params={"email": email}))
