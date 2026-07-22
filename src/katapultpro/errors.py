"""Error types and error-string constants for the Katapult Pro SDK."""

from enum import StrEnum

from katapultpro._internal.envelope import Meta


class ErrorType(StrEnum):
    """Machine-readable error types from the standard v3 error envelope.

    Route-handler errors return one of these values in the response ``type``
    field. See ``concepts/responses-and-errors.md`` in the API docs.
    """

    MISSING_PARAMETER = "missing_parameter"
    MISSING_REQUIRED_FIELD = "missing_required_field"
    INVALID_FIELD = "invalid_field"
    INVALID_ID = "invalid_id"
    INVALID_FILE_TYPE = "invalid_file_type"
    INVALID_REQUEST = "invalid_request"
    INVALID_TIMESTAMP = "invalid_timestamp"
    INVALID_LIMIT = "invalid_limit"
    NOT_FOUND = "not_found"
    FORBIDDEN = "forbidden"
    TOKEN_RATE_LIMIT_EXCEEDED = "token_rate_limit_exceeded"
    EXTENDED_ACCESS_REQUIRED = "extended_access_required"
    INTERNAL_ERROR = "internal_error"


class AuthErrorType(StrEnum):
    """String values returned by the v3 auth-error envelope.

    Auth/middleware failures return ``{"error": "..."}`` (no ``meta``) with one
    of these values. Surfaced via :attr:`APIError.message` when
    :meth:`APIError.is_auth_error` is True.
    """

    MISSING_API_KEY = "MISSING API KEY"
    INVALID_API_KEY = "INVALID API KEY"
    INVALID_USER = "INVALID USER"
    PERMISSION_DENIED = "PERMISSION DENIED"
    GENERAL_RATE_LIMIT_EXCEEDED = "GENERAL RATE LIMIT EXCEEDED"
    INTERNAL_ERROR = "INTERNAL ERROR"


class KatapultProError(Exception):
    """Base exception for all Katapult Pro SDK errors."""


class MissingAPIKeyError(KatapultProError):
    """Raised when API key is not provided."""

    def __init__(self) -> None:
        super().__init__("katapultpro: API key is required")


class APIError(KatapultProError):
    """Error returned from the Katapult Pro API.

    Folds both v3 envelope shapes into a single exception:

    * Standard route-handler errors — ``message``, ``error_type``, and ``meta``
      are populated; ``error_type`` is one of the :class:`ErrorType` values.
    * Auth/middleware errors — ``message`` holds the :class:`AuthErrorType`
      value, ``error_type`` is empty, and ``meta`` is ``None``.
      :meth:`is_auth_error` reports True in that case.

    Attributes:
        status_code: HTTP status code.
        message: Human-readable error message.
        error_type: Machine-readable error type from the API (empty on auth errors).
        meta: Token bucket metadata (None on auth errors).
    """

    def __init__(
        self,
        status_code: int,
        message: str,
        error_type: str,
        meta: Meta | None = None,
        *,
        auth_error: bool = False,
    ) -> None:
        self.status_code = status_code
        self.message = message
        self.error_type = error_type
        self.meta = meta
        self._auth_error = auth_error
        super().__init__(f"API error {status_code} ({error_type}): {message}")

    def is_auth_error(self) -> bool:
        """Return True if this error came from the v3 auth-error envelope shape."""
        return self._auth_error

    def __repr__(self) -> str:
        return (
            f"APIError(status_code={self.status_code}, "
            f"error_type={self.error_type!r}, message={self.message!r})"
        )
