"""HTTP transport layer for Katapult Pro API."""

from typing import Any, BinaryIO

import httpx
from pydantic import BaseModel

from katapultpro._internal.envelope import Envelope, Meta
from katapultpro._internal.ratelimit import RateLimiter
from katapultpro._internal.request import Doer
from katapultpro.errors import APIError


class Transport(Doer):
    """HTTP transport implementing the Doer interface.

    Handles authentication, request serialization, response envelope unwrapping,
    and rate limiting.
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://katapultpro.com/api",
        http_client: httpx.Client | None = None,
        rate_limiter: RateLimiter | None = None,
    ) -> None:
        """Initialize transport.

        Args:
            api_key: Katapult Pro API key
            base_url: Base URL for API requests
            http_client: Optional custom httpx client
            rate_limiter: Optional rate limiter instance
        """
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        self._client = http_client or httpx.Client(timeout=30.0)
        self._rate_limiter = rate_limiter
        self._last_meta: Meta | None = None

    @property
    def last_meta(self) -> Meta | None:
        """Get metadata from the last API response."""
        return self._last_meta

    def do(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, str] | None = None,
        body: Any | None = None,
        out_type: type | None = None,
    ) -> Any:
        """Execute an HTTP request with JSON body."""
        if self._rate_limiter:
            self._rate_limiter.wait()

        url = f"{self._base_url}{path}"
        params = {"api_key": self._api_key}
        if query:
            params.update(query)

        json_body = None
        if body is not None:
            if isinstance(body, BaseModel):
                json_body = body.model_dump(exclude_none=True)
            elif isinstance(body, dict):
                json_body = {k: v for k, v in body.items() if v is not None}
            else:
                json_body = body

        response = self._client.request(
            method=method,
            url=url,
            params=params,
            json=json_body,
        )

        return self._handle_response(response, out_type)

    def do_with_body(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, str] | None = None,
        content_type: str,
        body: BinaryIO,
        out_type: type | None = None,
    ) -> Any:
        """Execute an HTTP request with raw body (for photo uploads)."""
        if self._rate_limiter:
            self._rate_limiter.wait()

        url = f"{self._base_url}{path}"
        params = {"api_key": self._api_key}
        if query:
            params.update(query)

        content = body.read()
        response = self._client.request(
            method=method,
            url=url,
            params=params,
            content=content,
            headers={"Content-Type": content_type},
        )

        return self._handle_response(response, out_type)

    def _handle_response(self, response: httpx.Response, out_type: type | None) -> Any:
        """Process API response, unwrapping envelope and handling errors.

        Handles both v3 envelope shapes: the standard
        ``{status, data, message, type, meta}`` shape from route handlers, and
        the ``{error}`` shape returned by auth/middleware before a handler runs.
        The latter is surfaced with ``APIError.is_auth_error() == True``.
        """
        # Parse envelope
        try:
            envelope = Envelope.model_validate(response.json())
        except Exception as e:
            # Non-JSON response or invalid envelope
            if not response.is_success:
                raise APIError(
                    status_code=response.status_code,
                    message=response.text or "Unknown error",
                    error_type="http_error",
                ) from e
            raise

        # Auth/middleware error shape: { "error": "..." }, no meta.
        if envelope.is_auth_error():
            raise APIError(
                status_code=response.status_code,
                message=envelope.error or "Unknown error",
                error_type="",
                meta=None,
                auth_error=True,
            )

        # Store metadata for token bucket tracking
        self._last_meta = envelope.meta

        # Standard route-handler error envelope
        if envelope.is_error() or not response.is_success:
            raise APIError(
                status_code=response.status_code,
                message=envelope.message or "Unknown error",
                error_type=envelope.type or "unknown",
                meta=envelope.meta,
            )

        # Return parsed data
        if envelope.data is None:
            return None

        if out_type is not None and issubclass(out_type, BaseModel):
            if isinstance(envelope.data, list):
                return [out_type.model_validate(item) for item in envelope.data]
            return out_type.model_validate(envelope.data)

        return envelope.data

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> "Transport":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()
