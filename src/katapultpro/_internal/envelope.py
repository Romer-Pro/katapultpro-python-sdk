"""Response envelope handling for Katapult Pro API v3."""

from typing import Any

from pydantic import BaseModel


class Meta(BaseModel):
    """Token bucket metadata from API responses.

    ``token_count`` is the number of tokens remaining after the request. For
    callers with extended API access, the value is always the fixed placeholder
    ``9999999999`` — the bucket resets to full on every call, so it never
    meaningfully depletes and consumers should not compute refill deltas from
    it. See ``../rate-limits.md`` in the API docs for details.
    """

    token_count: int | None = None
    last_refill_time: int | None = None


class Envelope(BaseModel):
    """Katapult Pro v3 response envelope.

    Handles both response shapes:

    * Standard route-handler responses — ``{status, data?, message?, type?, meta?}``.
    * Auth/middleware errors returned before a handler runs — ``{error}`` with
      no ``status`` and no ``meta``.

    ``status`` is optional so pydantic can accept the auth-error shape.
    Callers use :meth:`is_error` and :meth:`is_auth_error` to distinguish.
    """

    status: str | None = None
    data: Any | None = None
    message: str | None = None
    type: str | None = None
    meta: Meta | None = None
    error: str | None = None

    def is_error(self) -> bool:
        """Return True if the envelope represents any error condition."""
        return self.status == "error" or self.error is not None

    def is_auth_error(self) -> bool:
        """Return True if this is the auth/middleware error shape (``{error}`` only)."""
        return self.status is None and self.error is not None
