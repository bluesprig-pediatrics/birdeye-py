"""Sync and async HTTP transport for BirdEye API."""

from __future__ import annotations

import time
from typing import Any

import httpx

from birdeye._exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)


def _raise_for_status(response: httpx.Response) -> None:
    """Parse error response and raise appropriate exception."""
    if response.is_success:
        return

    try:
        body = response.json()
        code = body.get("code", 0)
        message = body.get("message", response.reason_phrase or "Unknown error")
    except Exception:
        code = 0
        message = response.reason_phrase or "Unknown error"

    status = response.status_code

    if status == 401 or code == 88:
        raise AuthenticationError(
            message=message, status_code=status, error_code=code
        )
    if status == 429 or code == 89:
        retry_after_raw = response.headers.get("Retry-After")
        retry_after = float(retry_after_raw) if retry_after_raw else None
        raise RateLimitError(
            message=message,
            status_code=status,
            error_code=code,
            retry_after=retry_after,
        )
    if status == 404:
        raise NotFoundError(message=message, status_code=status, error_code=code)
    if status == 400:
        raise ValidationError(
            message=message, status_code=status, error_code=code
        )

    raise APIError(message=message, status_code=status, error_code=code)


class SyncTransport:
    """Synchronous HTTP transport using httpx.Client."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        timeout: float,
        max_retries: int,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        headers = {"x-api-key": api_key, **(default_headers or {})}
        self._client = httpx.Client(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
        )
        self._max_retries = max_retries

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                response = self._client.request(
                    method, path, params=params, json=json, headers=headers
                )
                _raise_for_status(response)
                if not response.content:
                    return None
                return response.json()
            except RateLimitError as e:
                last_exc = e
                if attempt < self._max_retries:
                    wait = e.retry_after or (2**attempt)
                    time.sleep(wait)
                    continue
                raise
            except APIError as e:
                last_exc = e
                if e.status_code >= 500 and attempt < self._max_retries:
                    time.sleep(2**attempt)
                    continue
                raise

        raise last_exc  # type: ignore[misc]

    def close(self) -> None:
        self._client.close()


class AsyncTransport:
    """Asynchronous HTTP transport using httpx.AsyncClient."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        timeout: float,
        max_retries: int,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        headers = {"x-api-key": api_key, **(default_headers or {})}
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers=headers,
            timeout=timeout,
        )
        self._max_retries = max_retries

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        import asyncio

        last_exc: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                response = await self._client.request(
                    method, path, params=params, json=json, headers=headers
                )
                _raise_for_status(response)
                if not response.content:
                    return None
                return response.json()
            except RateLimitError as e:
                last_exc = e
                if attempt < self._max_retries:
                    wait = e.retry_after or (2**attempt)
                    await asyncio.sleep(wait)
                    continue
                raise
            except APIError as e:
                last_exc = e
                if e.status_code >= 500 and attempt < self._max_retries:
                    await asyncio.sleep(2**attempt)
                    continue
                raise

        raise last_exc  # type: ignore[misc]

    async def close(self) -> None:
        await self._client.aclose()
