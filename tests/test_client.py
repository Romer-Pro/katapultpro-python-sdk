"""Tests for the main client."""

import pytest

from katapultpro import (
    DEFAULT_RATE_LIMIT_INTERVAL,
    APIError,
    Client,
    JobScope,
    MissingAPIKeyError,
)


class TestClient:
    """Tests for Client initialization."""

    def test_missing_api_key_raises_error(self) -> None:
        """Test that empty API key raises MissingAPIKeyError."""
        with pytest.raises(MissingAPIKeyError) as exc_info:
            Client("")

        assert "API key is required" in str(exc_info.value)

    def test_client_creation_with_api_key(self) -> None:
        """Test client can be created with valid API key."""
        client = Client("test-api-key")
        assert client is not None
        client.close()

    def test_client_context_manager(self) -> None:
        """Test client works as context manager."""
        with Client("test-api-key") as client:
            assert client is not None

    def test_client_with_custom_base_url(self) -> None:
        """Test client accepts custom base URL."""
        client = Client("test-api-key", base_url="https://custom.api.com")
        assert client is not None
        client.close()

    def test_client_with_rate_limiting(self) -> None:
        """Test client accepts rate limiting configuration."""
        client = Client(
            "test-api-key",
            rate_limit_interval=DEFAULT_RATE_LIMIT_INTERVAL,
        )
        assert client is not None
        client.close()

    def test_job_scope_creation(self) -> None:
        """Test creating a job scope from client."""
        client = Client("test-api-key")
        scope = client.job("job-123")

        assert isinstance(scope, JobScope)
        assert scope.job_id == "job-123"
        client.close()


class TestAPIError:
    """Tests for APIError."""

    def test_api_error_attributes(self) -> None:
        """Test APIError has correct attributes."""
        error = APIError(
            status_code=404,
            message="Job not found",
            error_type="not_found",
        )

        assert error.status_code == 404
        assert error.message == "Job not found"
        assert error.error_type == "not_found"
        assert error.meta is None

    def test_api_error_string_representation(self) -> None:
        """Test APIError string representation."""
        error = APIError(
            status_code=429,
            message="Rate limited",
            error_type="rate_limited",
        )

        assert "429" in str(error)
        assert "rate_limited" in str(error)
        assert "Rate limited" in str(error)

    def test_api_error_repr(self) -> None:
        """Test APIError repr."""
        error = APIError(
            status_code=500,
            message="Internal error",
            error_type="server_error",
        )

        repr_str = repr(error)
        assert "APIError" in repr_str
        assert "500" in repr_str
        assert "server_error" in repr_str
