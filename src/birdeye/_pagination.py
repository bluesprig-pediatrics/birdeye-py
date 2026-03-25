"""Pagination support for BirdEye API list endpoints."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable, Iterator
from dataclasses import dataclass
from typing import Any, Generic, TypeVar

from birdeye.models._base import BirdEyeModel

T = TypeVar("T", bound=BirdEyeModel)

MAX_WINDOW = 100_000


@dataclass
class PaginatedResponse(Generic[T]):
    """A page of results from a paginated endpoint."""

    items: list[T]
    total_count: int
    start_index: int
    count: int

    @property
    def has_more(self) -> bool:
        return self.start_index + len(self.items) < self.total_count


class PageIterator(Generic[T]):
    """Synchronous iterator that auto-paginates through all pages."""

    def __init__(
        self,
        *,
        first_page: PaginatedResponse[T],
        fetcher: Callable[[int, int], PaginatedResponse[T]],
        count: int,
    ) -> None:
        self._first_page = first_page
        self._fetcher = fetcher
        self._count = count

    def __iter__(self) -> Iterator[T]:
        page = self._first_page
        yield from page.items

        while page.has_more:
            next_start = page.start_index + len(page.items)
            if next_start + self._count > MAX_WINDOW:
                break
            page = self._fetcher(next_start, self._count)
            yield from page.items


class AsyncPageIterator(Generic[T]):
    """Asynchronous iterator that auto-paginates through all pages."""

    def __init__(
        self,
        *,
        first_page: PaginatedResponse[T],
        fetcher: Callable[..., Any],  # async callable returning Awaitable[PaginatedResponse[T]]
        count: int,
    ) -> None:
        self._first_page = first_page
        self._fetcher = fetcher
        self._count = count

    async def __aiter__(self) -> AsyncIterator[T]:
        page = self._first_page
        for item in page.items:
            yield item

        while page.has_more:
            next_start = page.start_index + len(page.items)
            if next_start + self._count > MAX_WINDOW:
                break
            page = await self._fetcher(next_start, self._count)
            for item in page.items:
                yield item
