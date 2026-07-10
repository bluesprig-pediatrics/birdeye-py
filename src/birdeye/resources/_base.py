"""Base resource classes for sync and async API access."""

from __future__ import annotations

from typing import Any

from birdeye._transport import AsyncTransport, SyncTransport


class SyncResource:
    """Base class for synchronous resource classes."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport

    def _get(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self._transport.request("GET", path, params=params)

    def _post(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        return self._transport.request("POST", path, params=params, json=json, headers=headers)

    def _put(self, path: str, *, params: dict[str, Any] | None = None, json: Any | None = None) -> Any:
        return self._transport.request("PUT", path, params=params, json=json)

    def _delete(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return self._transport.request("DELETE", path, params=params)


class AsyncResource:
    """Base class for asynchronous resource classes."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport

    async def _get(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return await self._transport.request("GET", path, params=params)

    async def _post(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any | None = None,
        headers: dict[str, str] | None = None,
    ) -> Any:
        return await self._transport.request("POST", path, params=params, json=json, headers=headers)

    async def _put(self, path: str, *, params: dict[str, Any] | None = None, json: Any | None = None) -> Any:
        return await self._transport.request("PUT", path, params=params, json=json)

    async def _delete(self, path: str, *, params: dict[str, Any] | None = None) -> Any:
        return await self._transport.request("DELETE", path, params=params)
