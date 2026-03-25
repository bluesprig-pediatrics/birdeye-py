"""Exception hierarchy for BirdEye API errors."""


class BirdEyeError(Exception):
    """Base exception for all BirdEye errors."""


class APIError(BirdEyeError):
    """Error returned by the BirdEye API."""

    def __init__(
        self,
        *,
        message: str,
        status_code: int,
        error_code: int,
    ) -> None:
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)


class AuthenticationError(APIError):
    """Invalid or missing API key (error code 88)."""


class RateLimitError(APIError):
    """Rate limit exceeded (HTTP 429, error code 89)."""

    def __init__(
        self,
        *,
        message: str,
        status_code: int,
        error_code: int,
        retry_after: float | None = None,
    ) -> None:
        self.retry_after = retry_after
        super().__init__(
            message=message,
            status_code=status_code,
            error_code=error_code,
        )


class NotFoundError(APIError):
    """Resource not found (HTTP 404)."""


class ValidationError(APIError):
    """Bad request / validation error (HTTP 400)."""
