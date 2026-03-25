from unittest.mock import MagicMock

from birdeye._pagination import PaginatedResponse, PageIterator
from birdeye.models._base import BirdEyeModel


class Item(BirdEyeModel):
    name: str


def test_paginated_response_fields():
    resp = PaginatedResponse[Item](
        items=[Item(name="a"), Item(name="b")],
        total_count=10,
        start_index=0,
        count=2,
    )
    assert len(resp.items) == 2
    assert resp.total_count == 10
    assert resp.has_more is True


def test_paginated_response_no_more():
    resp = PaginatedResponse[Item](
        items=[Item(name="a")],
        total_count=1,
        start_index=0,
        count=1,
    )
    assert resp.has_more is False


def test_page_iterator():
    """Test that PageIterator fetches pages until exhausted."""
    call_count = 0

    def fetcher(start_index: int, count: int) -> PaginatedResponse[Item]:
        nonlocal call_count
        call_count += 1
        if start_index == 0:
            return PaginatedResponse[Item](
                items=[Item(name="a"), Item(name="b")],
                total_count=3,
                start_index=0,
                count=2,
            )
        else:
            return PaginatedResponse[Item](
                items=[Item(name="c")],
                total_count=3,
                start_index=2,
                count=2,
            )

    first_page = fetcher(0, 2)
    iterator = PageIterator(first_page=first_page, fetcher=fetcher, count=2)
    items = list(iterator)
    assert [i.name for i in items] == ["a", "b", "c"]
    assert call_count == 2  # initial + 1 follow-up


def test_page_iterator_single_page():
    """No follow-up fetches when first page contains all items."""
    first_page = PaginatedResponse[Item](
        items=[Item(name="a")],
        total_count=1,
        start_index=0,
        count=10,
    )
    fetcher = MagicMock()
    iterator = PageIterator(first_page=first_page, fetcher=fetcher, count=10)
    items = list(iterator)
    assert [i.name for i in items] == ["a"]
    fetcher.assert_not_called()
