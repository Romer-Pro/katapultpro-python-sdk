"""Request interface for domain clients."""

from abc import ABC, abstractmethod
from typing import Any, BinaryIO


class Doer(ABC):
    """Abstract interface for making API requests.

    All domain clients receive a Doer implementation, enabling clean
    dependency injection and testability.
    """

    @abstractmethod
    def do(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, str] | None = None,
        body: Any | None = None,
        out_type: type | None = None,
    ) -> Any:
        """Execute an HTTP request with JSON body.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            path: API path (e.g., "/v3/jobs")
            query: Optional query parameters
            body: Optional request body (will be serialized to JSON)
            out_type: Optional Pydantic model type for response parsing

        Returns:
            Parsed response data, or None for DELETE requests

        Raises:
            APIError: If the API returns an error response
        """
        ...

    @abstractmethod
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
        """Execute an HTTP request with raw body (for photo uploads).

        Args:
            method: HTTP method
            path: API path
            query: Optional query parameters
            content_type: Content-Type header value
            body: Raw body content as file-like object
            out_type: Optional Pydantic model type for response parsing

        Returns:
            Parsed response data

        Raises:
            APIError: If the API returns an error response
        """
        ...
