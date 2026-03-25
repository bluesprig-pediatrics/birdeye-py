"""
Demonstrates error handling with the BirdEye client.

Shows how to catch and respond to the specific exception types raised by
the library:

- AuthenticationError  -- invalid or missing API key (error code 88)
- RateLimitError       -- too many requests (HTTP 429); includes retry_after
- NotFoundError        -- the requested resource does not exist (HTTP 404)
- BirdEyeError         -- base class; catches any other library error

Run:
    BIRDEYE_API_KEY=your_key python examples/error_handling.py
"""

import os

from birdeye import BirdEye, AuthenticationError, BirdEyeError, NotFoundError, RateLimitError

API_KEY = os.environ["BIRDEYE_API_KEY"]


def main() -> None:
    with BirdEye(api_key=API_KEY) as client:
        try:
            business = client.business.get(business_id="NONEXISTENT_ID")
            print(f"Business: {business.name}")

        except AuthenticationError as exc:
            # The API key is invalid or has been revoked.
            print(f"Authentication failed (error code {exc.error_code}): {exc.message}")

        except RateLimitError as exc:
            # The account has exceeded its request quota.
            retry_msg = f" Retry after {exc.retry_after}s." if exc.retry_after else ""
            print(f"Rate limit exceeded.{retry_msg}")

        except NotFoundError as exc:
            # The requested business ID does not exist.
            print(f"Resource not found (HTTP {exc.status_code}): {exc.message}")

        except BirdEyeError as exc:
            # Catch-all for any other error raised by the library.
            print(f"Unexpected BirdEye error: {exc}")


if __name__ == "__main__":
    main()
