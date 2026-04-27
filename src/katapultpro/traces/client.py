"""Traces API client."""

from katapultpro._internal.request import Doer
from katapultpro.traces.types import (
    CreateTraceRequest,
    Trace,
    UpdateTraceOptions,
    UpdateTraceRequest,
)


class TracesClient:
    """Client for the Traces API within a job scope.

    Provides methods for listing, creating, updating, and deleting traces.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize traces client.

        Args:
            doer: Request executor
            job_id: Parent job ID
        """
        self._doer = doer
        self._job_id = job_id

    def list(self) -> list[Trace]:
        """List all traces in the job.

        Returns:
            List of traces
        """
        result = self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/traces", out_type=Trace
        )
        return result if isinstance(result, list) else []

    def get(self, trace_id: str) -> Trace:
        """Get a specific trace.

        Args:
            trace_id: Trace ID

        Returns:
            Trace details
        """
        return self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/traces/{trace_id}", out_type=Trace
        )

    def create(self, request: CreateTraceRequest) -> Trace:
        """Create a new trace.

        Args:
            request: Trace creation parameters

        Returns:
            Created trace
        """
        return self._doer.do(
            "POST", f"/v3/jobs/{self._job_id}/traces", body=request, out_type=Trace
        )

    def update(
        self,
        trace_id: str,
        request: UpdateTraceRequest,
        options: UpdateTraceOptions | None = None,
    ) -> Trace:
        """Update an existing trace.

        Args:
            trace_id: Trace ID
            request: Update parameters
            options: Update options

        Returns:
            Updated trace
        """
        query = None
        if options and options.only_if_exists:
            query = {"only_if_exists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/traces/{trace_id}",
            query=query,
            body=request,
            out_type=Trace,
        )

    def delete(self, trace_id: str) -> None:
        """Delete a trace.

        Args:
            trace_id: Trace ID
        """
        self._doer.do("DELETE", f"/v3/jobs/{self._job_id}/traces/{trace_id}")
