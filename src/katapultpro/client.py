"""Main Katapult Pro SDK client."""

from typing import Any, BinaryIO

import httpx

from katapultpro._internal.envelope import Meta
from katapultpro._internal.ratelimit import DEFAULT_RATE_LIMIT_INTERVAL, RateLimiter
from katapultpro._internal.request import Doer
from katapultpro._internal.transport import Transport
from katapultpro.companies import CompaniesClient
from katapultpro.connections import ConnectionsClient
from katapultpro.errors import MissingAPIKeyError
from katapultpro.jobs import (
    CreateJobRequest,
    GetJobOptions,
    Job,
    JobsClient,
    JobStatus,
    ListJobsOptions,
    UpdateJobRequest,
)
from katapultpro.models import GetModelOptions, ModelsClient
from katapultpro.nodes import NodesClient
from katapultpro.photos import PhotosClient
from katapultpro.traces import TracesClient
from katapultpro.users import (
    SetUserActiveStateRequest,
    User,
    UserActiveState,
    UserListItem,
    UsersClient,
)


class JobScope:
    """Scoped client for operations within a specific job.

    Provides access to all sub-resources (nodes, connections, photos, etc.)
    without needing to repeat the job ID.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize job scope.

        Args:
            doer: Request executor
            job_id: Job ID for this scope
        """
        self._doer = doer
        self._job_id = job_id

    @property
    def job_id(self) -> str:
        """Get the job ID for this scope."""
        return self._job_id

    def get(self, options: GetJobOptions | None = None) -> Job:
        """Get job details.

        Args:
            options: Optional retrieval options

        Returns:
            Job details
        """
        query = None
        if options and options.paths:
            query = {"paths": ",".join(options.paths)}

        return self._doer.do("GET", f"/v3/jobs/{self._job_id}", query=query, out_type=Job)

    def update(self, request: UpdateJobRequest) -> Job:
        """Update the job.

        Args:
            request: Update parameters

        Returns:
            Updated job
        """
        return self._doer.do(
            "POST", f"/v3/jobs/{self._job_id}", body=request, out_type=Job
        )

    def status(self) -> JobStatus:
        """Get job status.

        Returns:
            Current job status
        """
        result = self._doer.do("GET", f"/v3/jobs/{self._job_id}/status")
        return JobStatus(result["status"])

    def set_status(self, status: JobStatus) -> None:
        """Update job status.

        Args:
            status: New status
        """
        self._doer.do(
            "POST", f"/v3/jobs/{self._job_id}/status", body={"status": status.value}
        )

    def raw_write(self, payload: dict[str, Any]) -> None:
        """Restricted raw job write — see :meth:`JobsClient.raw_write`."""
        self._doer.do("POST", f"/v3/jobs/{self._job_id}/raw", body=payload)

    def nodes(self) -> NodesClient:
        """Get the nodes client for this job.

        Returns:
            Nodes client
        """
        return NodesClient(self._doer, self._job_id)

    def connections(self) -> ConnectionsClient:
        """Get the connections client for this job.

        Returns:
            Connections client
        """
        return ConnectionsClient(self._doer, self._job_id)

    def photos(self) -> PhotosClient:
        """Get the photos client for this job.

        Returns:
            Photos client
        """
        return PhotosClient(self._doer, self._job_id)

    def traces(self) -> TracesClient:
        """Get the traces client for this job.

        Returns:
            Traces client
        """
        return TracesClient(self._doer, self._job_id)


class Client(Doer):
    """Katapult Pro API client.

    The main entry point for interacting with the Katapult Pro API v3.
    Supports both direct method calls and scoped access patterns.

    Example usage:
        ```python
        from katapultpro import Client

        # Create client
        client = Client(api_key="your-api-key")

        # List all jobs
        jobs = client.list_jobs()

        # Use scoped access (recommended)
        scope = client.job("job-123")
        nodes = scope.nodes().list()
        connections = scope.connections().list()

        # Or direct access
        nodes = client.list_nodes("job-123")
        ```
    """

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://katapultpro.com/api",
        http_client: httpx.Client | None = None,
        rate_limit_interval: float | None = None,
    ) -> None:
        """Initialize the Katapult Pro client.

        Args:
            api_key: Katapult Pro API key (required)
            base_url: Base URL for API requests (default: https://katapultpro.com/api)
            http_client: Optional custom httpx client
            rate_limit_interval: Optional rate limit interval in seconds
                (default: None, use DEFAULT_RATE_LIMIT_INTERVAL for 50ms)

        Raises:
            MissingAPIKeyError: If api_key is empty
        """
        if not api_key:
            raise MissingAPIKeyError()

        rate_limiter = None
        if rate_limit_interval is not None:
            rate_limiter = RateLimiter(rate_limit_interval)

        self._transport = Transport(
            api_key,
            base_url=base_url,
            http_client=http_client,
            rate_limiter=rate_limiter,
        )

    @property
    def last_meta(self) -> Meta | None:
        """Get metadata from the last API response.

        Returns:
            Token bucket metadata, or None if no request has been made
        """
        return self._transport.last_meta

    # =========================================================================
    # Doer interface implementation
    # =========================================================================

    def do(
        self,
        method: str,
        path: str,
        *,
        query: dict[str, str] | None = None,
        body: Any | None = None,
        out_type: type | None = None,
    ) -> Any:
        """Execute an HTTP request."""
        return self._transport.do(method, path, query=query, body=body, out_type=out_type)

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
        """Execute an HTTP request with raw body."""
        return self._transport.do_with_body(
            method, path, query=query, content_type=content_type, body=body, out_type=out_type
        )

    # =========================================================================
    # Scoped access
    # =========================================================================

    def job(self, job_id: str) -> JobScope:
        """Get a scoped client for a specific job.

        Args:
            job_id: Job ID

        Returns:
            Scoped job client
        """
        return JobScope(self, job_id)

    def jobs(self) -> JobsClient:
        """Get the jobs client.

        Returns:
            Jobs client
        """
        return JobsClient(self)

    def models(self) -> ModelsClient:
        """Get the models client (``GET /v3/models``, ``GET /v3/models/{key}``)."""
        return ModelsClient(self)

    def users(self) -> UsersClient:
        """Get the users client.

        Endpoints: ``GET /v3/users``, ``GET /v3/users/{id}``, restricted active_state.
        """
        return UsersClient(self)

    def company(self, company_id: str) -> CompaniesClient:
        """Get a company-scoped client for tracked-actions and action-models endpoints.

        ``company_id`` must match the caller's own user group; other companies
        return ``ErrorType.FORBIDDEN``.
        """
        return CompaniesClient(self, company_id)

    # =========================================================================
    # Direct job methods (convenience)
    # =========================================================================

    def list_jobs(self, options: ListJobsOptions | None = None) -> list[Job]:
        """List all jobs.

        Args:
            options: Optional filters — see :class:`ListJobsOptions`.

        Returns:
            List of jobs, ordered by ``last_updated`` descending.
        """
        return self.jobs().list(options)

    def get_job(self, job_id: str, options: GetJobOptions | None = None) -> Job:
        """Get a specific job.

        Args:
            job_id: Job ID
            options: Optional retrieval options

        Returns:
            Job details
        """
        return self.jobs().get(job_id, options)

    def create_job(self, request: CreateJobRequest) -> Job:
        """Create a new job.

        Args:
            request: Job creation parameters

        Returns:
            Created job
        """
        return self.jobs().create(request)

    def update_job(self, job_id: str, request: UpdateJobRequest) -> Job:
        """Update an existing job.

        Args:
            job_id: Job ID
            request: Update parameters

        Returns:
            Updated job
        """
        return self.jobs().update(job_id, request)

    def get_job_status(self, job_id: str) -> JobStatus:
        """Get job status.

        Args:
            job_id: Job ID

        Returns:
            Current job status
        """
        return self.jobs().get_status(job_id)

    def update_job_status(self, job_id: str, status: JobStatus) -> None:
        """Update job status.

        Args:
            job_id: Job ID
            status: New status
        """
        self.jobs().set_status(job_id, status)

    def raw_write_job(self, job_id: str, payload: dict[str, Any]) -> None:
        """Restricted raw job write — see :meth:`JobsClient.raw_write`."""
        self.jobs().raw_write(job_id, payload)

    # =========================================================================
    # Direct models / users / companies methods (convenience)
    # =========================================================================

    def list_models(self) -> dict[str, Any]:
        """List available model keys/options (``GET /v3/models``)."""
        return self.models().list()

    def get_model(
        self, model_key: str, options: GetModelOptions | None = None
    ) -> dict[str, Any]:
        """Fetch model data.

        Pass ``options.paths`` in production; the full-model request requires
        extended API access and is disabled in production.
        """
        return self.models().get(model_key, options)

    def list_users(self) -> list[UserListItem]:
        """List users in the caller's company (admin-only) — ``GET /v3/users``."""
        return self.users().list()

    def get_user(self, user_id: str) -> User:
        """Get a user; admin-only for another user's record. ``GET /v3/users/{id}``."""
        return self.users().get(user_id)

    def get_user_active_state(self, user_id: str) -> UserActiveState | None:
        """Restricted: get a user's active state. ``GET /v3/users/{id}/active_state``."""
        return self.users().get_active_state(user_id)

    def set_user_active_state(
        self, user_id: str, request: SetUserActiveStateRequest
    ) -> UserActiveState:
        """Restricted: set a user's active state. ``POST /v3/users/{id}/active_state``."""
        return self.users().set_active_state(user_id, request)

    # =========================================================================
    # Context manager
    # =========================================================================

    def close(self) -> None:
        """Close the client and release resources."""
        self._transport.close()

    def __enter__(self) -> "Client":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


# Re-export default rate limit interval
__all__ = ["Client", "JobScope", "DEFAULT_RATE_LIMIT_INTERVAL"]
