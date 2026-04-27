"""Error types for Katapult Pro SDK."""

from katapultpro._internal.envelope import Meta


class KatapultProError(Exception):
    """Base exception for all Katapult Pro SDK errors."""


class MissingAPIKeyError(KatapultProError):
    """Raised when API key is not provided."""

    def __init__(self) -> None:
        super().__init__("katapultpro: API key is required")


class APIError(KatapultProError):
    """Error returned from the Katapult Pro API.

    Attributes:
        status_code: HTTP status code
        message: Human-readable error message
        error_type: API error type (e.g., "not_found", "rate_limited")
        meta: Token bucket metadata from response
    """

    def __init__(
        self,
        status_code: int,
        message: str,
        error_type: str,
        meta: Meta | None = None,
    ) -> None:
        self.status_code = status_code
        self.message = message
        self.error_type = error_type
        self.meta = meta
        super().__init__(f"API error {status_code} ({error_type}): {message}")

    def __repr__(self) -> str:
        return (
            f"APIError(status_code={self.status_code}, "
            f"error_type={self.error_type!r}, message={self.message!r})"
        )
