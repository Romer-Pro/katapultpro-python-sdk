"""Jobs API client."""

from katapultpro._internal.request import Doer
from katapultpro.jobs.types import (
    CreateJobRequest,
    GetJobOptions,
    Job,
    JobStatus,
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

    def list(self) -> list[Job]:
        """List all jobs.

        Returns:
            List of jobs
        """
        result = self._doer.do("GET", "/v3/jobs", out_type=Job)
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
