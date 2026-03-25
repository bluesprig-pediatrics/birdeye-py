"""Shared type aliases and enums."""

from enum import StrEnum
from typing import Any


class HttpMethod(StrEnum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    DELETE = "DELETE"


class SortOrder(StrEnum):
    ASC = "ASC"
    DESC = "DESC"


# Type alias for JSON-serializable data
JsonDict = dict[str, Any]
