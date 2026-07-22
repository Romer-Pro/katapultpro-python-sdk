"""Jobs API client."""

from typing import Any

from katapultpro._internal.request import Doer
from katapultpro.jobs.types import (
    CreateJobRequest,
    GetJobOptions,
    Job,
    JobStatus,
    ListJobsOptions,
    UpdateJobRequest,
)


class JobsClient:
    """Client for the Jobs API.

    Provides methods for listing, creating, updating, and managing jobs.
    """

    def __init__(self, doer: Doer) -> None:
        """Initialize jobs client.

        Args:
            doer: Request executor (typically the main Client)
        """
        self._doer = doer

    def list(self, options: ListJobsOptions | None = None) -> list[Job]:
        """List all jobs.

        Args:
            options: Optional filters — see :class:`ListJobsOptions`.

        Returns:
            List of jobs, ordered by ``last_updated`` descending.
        """
        query: dict[str, str] | None = None
        if options is not None:
            query = {}
            if options.include_archived:
                query["includeArchived"] = "true"
            if options.metadata_filter:
                query["metadataFilter"] = options.metadata_filter
            if options.list:
                query["list"] = "true"
            if options.last_updated:
                query["last_updated"] = options.last_updated
            if options.limit is not None and options.limit > 0:
                query["limit"] = str(options.limit)
            if not query:
                query = None

        result = self._doer.do("GET", "/v3/jobs", query=query, out_type=Job)
        return result if isinstance(result, list) else []

    def get(self, job_id: str, options: GetJobOptions | None = None) -> Job:
        """Get a specific job.

        Args:
            job_id: Job ID
            options: Optional retrieval options (paths to include)

        Returns:
            Job details
        """
        query = None
        if options and options.paths:
            query = {"paths": ",".join(options.paths)}

        return self._doer.do("GET", f"/v3/jobs/{job_id}", query=query, out_type=Job)

    def create(self, request: CreateJobRequest) -> Job:
        """Create a new job.

        Args:
            request: Job creation parameters

        Returns:
            Created job
        """
        return self._doer.do("POST", "/v3/jobs", body=request, out_type=Job)

    def update(self, job_id: str, request: UpdateJobRequest) -> Job:
        """Update an existing job.

        Args:
            job_id: Job ID
            request: Update parameters

        Returns:
            Updated job
        """
        return self._doer.do("POST", f"/v3/jobs/{job_id}", body=request, out_type=Job)

    def get_status(self, job_id: str) -> JobStatus:
        """Get job status.

        Args:
            job_id: Job ID

        Returns:
            Current job status
        """
        result = self._doer.do("GET", f"/v3/jobs/{job_id}/status")
        return JobStatus(result["status"])

    def set_status(self, job_id: str, status: JobStatus) -> None:
        """Update job status.

        Args:
            job_id: Job ID
            status: New status
        """
        self._doer.do("POST", f"/v3/jobs/{job_id}/status", body={"status": status.value})

    def raw_write(self, job_id: str, payload: dict[str, Any]) -> None:
        """Write raw path/value data directly to a job.

        **Restricted.** Requires extended API access, which is disabled in
        production — production callers receive ``ErrorType.EXTENDED_ACCESS_REQUIRED``.

        ``payload`` maps job-relative paths (e.g. ``"nodes/{node_id}"`` or
        ``"nodes"``) to values; a ``None`` value deletes the path. See
        ``reference/restricted.md`` in the API docs for allowed top-level keys
        and reserved keys that must use :meth:`update` instead.

        Args:
            job_id: Job ID.
            payload: Map of job-relative paths to values.
        """
        self._doer.do("POST", f"/v3/jobs/{job_id}/raw", body=payload)
