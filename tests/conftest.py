"""Shared test fixtures."""

import pytest

BASE_URL = "https://api.birdeye.com/resources"


@pytest.fixture
def base_url() -> str:
    return BASE_URL


# The following fixtures depend on the transport module (birdeye._transport).
# They will be uncommented once Task 5 (Transport layer) is implemented.

# @pytest.fixture
# def sync_transport() -> SyncTransport:
#     return SyncTransport(
#         api_key="test-key",
#         base_url=BASE_URL,
#         timeout=10.0,
#         max_retries=0,
#     )
#
# @pytest.fixture
# def async_transport() -> AsyncTransport:
#     return AsyncTransport(
#         api_key="test-key",
#         base_url=BASE_URL,
#         timeout=10.0,
#         max_retries=0,
#     )
