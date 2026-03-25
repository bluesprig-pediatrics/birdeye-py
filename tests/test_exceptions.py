from birdeye._exceptions import (
    APIError,
    AuthenticationError,
    BirdEyeError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)


def test_birdeye_error_is_base():
    err = BirdEyeError("something broke")
    assert isinstance(err, Exception)
    assert str(err) == "something broke"


def test_api_error_carries_status_and_code():
    err = APIError(
        message="Bad thing",
        status_code=500,
        error_code=99,
    )
    assert err.status_code == 500
    assert err.error_code == 99
    assert err.message == "Bad thing"
    assert isinstance(err, BirdEyeError)


def test_authentication_error():
    err = AuthenticationError(
        message="Invalid API key",
        status_code=401,
        error_code=88,
    )
    assert isinstance(err, APIError)
    assert err.error_code == 88


def test_rate_limit_error_exposes_retry_after():
    err = RateLimitError(
        message="Rate limit exceeded",
        status_code=429,
        error_code=89,
        retry_after=30.0,
    )
    assert err.retry_after == 30.0
    assert isinstance(err, APIError)


def test_not_found_error():
    err = NotFoundError(
        message="Not found",
        status_code=404,
        error_code=0,
    )
    assert isinstance(err, APIError)


def test_validation_error():
    err = ValidationError(
        message="Bad request",
        status_code=400,
        error_code=1,
    )
    assert isinstance(err, APIError)
