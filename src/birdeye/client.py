"""BirdEye sync and async client entry points."""

from __future__ import annotations

from typing import Self

from birdeye._base_client import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT
from birdeye._transport import AsyncTransport, SyncTransport
from birdeye.resources.business import AsyncBusinessResource, BusinessResource


class BirdEye:
    """Synchronous BirdEye API client."""

    def __init__(self, *, api_key: str, base_url: str = DEFAULT_BASE_URL,
                 timeout: float = DEFAULT_TIMEOUT, max_retries: int = DEFAULT_MAX_RETRIES,
                 default_headers: dict[str, str] | None = None) -> None:
        self._transport = SyncTransport(api_key=api_key, base_url=base_url,
                                         timeout=timeout, max_retries=max_retries,
                                         default_headers=default_headers)
        self.business = BusinessResource(self._transport)

    def close(self) -> None:
        self._transport.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncBirdEye:
    """Asynchronous BirdEye API client."""

    def __init__(self, *, api_key: str, base_url: str = DEFAULT_BASE_URL,
                 timeout: float = DEFAULT_TIMEOUT, max_retries: int = DEFAULT_MAX_RETRIES,
                 default_headers: dict[str, str] | None = None) -> None:
        self._transport = AsyncTransport(api_key=api_key, base_url=base_url,
                                          timeout=timeout, max_retries=max_retries,
                                          default_headers=default_headers)
        self.business = AsyncBusinessResource(self._transport)

    async def close(self) -> None:
        await self._transport.close()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
