"""Shared type aliases and enums."""

import sys
from typing import Any

if sys.version_info >= (3, 11):
    from enum import StrEnum
else:
    from enum import Enum

    class StrEnum(str, Enum):  # type: ignore[no-redef]
        """Backport of StrEnum for Python < 3.11."""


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
