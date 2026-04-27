"""Tests for rate limiting."""

import time

from katapultpro._internal.ratelimit import DEFAULT_RATE_LIMIT_INTERVAL, RateLimiter


class TestRateLimiter:
    """Tests for RateLimiter."""

    def test_default_rate_limit_interval(self) -> None:
        """Test default rate limit is 50ms."""
        assert DEFAULT_RATE_LIMIT_INTERVAL == 0.05

    def test_rate_limiter_allows_immediate_first_request(self) -> None:
        """Test first request is not delayed."""
        limiter = RateLimiter(0.1)  # 100ms interval

        start = time.monotonic()
        limiter.wait()
        elapsed = time.monotonic() - start

        # First request should be immediate (< 10ms)
        assert elapsed < 0.01

    def test_rate_limiter_enforces_interval(self) -> None:
        """Test subsequent requests are delayed."""
        limiter = RateLimiter(0.05)  # 50ms interval

        limiter.wait()  # First request
        start = time.monotonic()
        limiter.wait()  # Second request
        elapsed = time.monotonic() - start

        # Second request should wait ~50ms
        assert elapsed >= 0.04  # Allow some tolerance
