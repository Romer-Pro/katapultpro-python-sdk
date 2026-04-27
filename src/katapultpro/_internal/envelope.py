"""Response envelope handling for Katapult Pro API v3."""

from typing import Any

from pydantic import BaseModel


class Meta(BaseModel):
    """Token bucket metadata from API responses."""

    token_count: int | None = None
    last_refill_time: int | None = None


class Envelope(BaseModel):
    """API v3 response envelope."""

    status: str
    data: Any | None = None
    message: str | None = None
    type: str | None = None
    meta: Meta | None = None

    def is_error(self) -> bool:
        """Check if response indicates an error."""
        return self.status == "error"
