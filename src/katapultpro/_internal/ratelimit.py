"""Rate limiting implementation for Katapult Pro API."""

import threading
import time


class RateLimiter:
    """Thread-safe rate limiter using token bucket pattern.

    Enforces minimum interval between requests to avoid hitting API rate limits.
    """

    def __init__(self, interval_seconds: float) -> None:
        """Initialize rate limiter.

        Args:
            interval_seconds: Minimum seconds between requests (e.g., 0.05 for 50ms)
        """
        self._interval = interval_seconds
        self._last_request: float = 0.0
        self._lock = threading.Lock()

    def wait(self) -> None:
        """Wait if necessary to respect rate limit, then mark request time."""
        with self._lock:
            now = time.monotonic()
            elapsed = now - self._last_request

            if elapsed < self._interval:
                sleep_time = self._interval - elapsed
                time.sleep(sleep_time)

            self._last_request = time.monotonic()


# Default rate limit: 1 request per 50ms (20 requests/second)
DEFAULT_RATE_LIMIT_INTERVAL = 0.05
