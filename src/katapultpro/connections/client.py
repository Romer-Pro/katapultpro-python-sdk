"""Connections API client."""

from typing import TYPE_CHECKING

from katapultpro._internal.request import Doer
from katapultpro.connections.types import (
    Connection,
    CreateConnectionRequest,
    UpdateConnectionOptions,
    UpdateConnectionRequest,
)

if TYPE_CHECKING:
    from katapultpro.sections.client import SectionsClient


class ConnectionScope:
    """Scoped client for operations on a specific connection."""

    def __init__(self, doer: Doer, job_id: str, connection_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._connection_id = connection_id

    @property
    def connection_id(self) -> str:
        """Get the connection ID for this scope."""
        return self._connection_id

    def get(self) -> Connection:
        """Get connection details.

        Returns:
            Connection details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}",
            out_type=Connection,
        )

    def update(
        self,
        request: UpdateConnectionRequest,
        options: UpdateConnectionOptions | None = None,
    ) -> Connection:
        """Update the connection.

        Args:
            request: Update parameters
            options: Update options

        Returns:
            Updated connection
        """
        query = None
        if options and options.only_if_exists:
            query = {"only_if_exists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}",
            query=query,
            body=request,
            out_type=Connection,
        )

    def delete(self) -> None:
        """Delete the connection."""
        self._doer.do(
            "DELETE", f"/v3/jobs/{self._job_id}/connections/{self._connection_id}"
        )

    def sections(self) -> "SectionsClient":
        """Get the sections client for this connection.

        Returns:
            Sections client scoped to this connection
        """
        from katapultpro.sections.client import SectionsClient

        return SectionsClient(self._doer, self._job_id, self._connection_id)


class ConnectionsClient:
    """Client for the Connections API within a job scope.

    Provides methods for listing, creating, updating, and deleting connections.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize connections client.

        Args:
            doer: Request executor
            job_id: Parent job ID
        """
        self._doer = doer
        self._job_id = job_id

    def list(self) -> list[Connection]:
        """List all connections in the job.

        Returns:
            List of connections
        """
        result = self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/connections", out_type=Connection
        )
        return result if isinstance(result, list) else []

    def get(self, connection_id: str) -> Connection:
        """Get a specific connection.

        Args:
            connection_id: Connection ID

        Returns:
            Connection details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/connections/{connection_id}",
            out_type=Connection,
        )

    def create(self, request: CreateConnectionRequest) -> Connection:
        """Create a new connection.

        Args:
            request: Connection creation parameters

        Returns:
            Created connection
        """
        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/connections",
            body=request,
            out_type=Connection,
        )

    def update(
        self,
        connection_id: str,
        request: UpdateConnectionRequest,
        options: UpdateConnectionOptions | None = None,
    ) -> Connection:
        """Update an existing connection.

        Args:
            connection_id: Connection ID
            request: Update parameters
            options: Update options

        Returns:
            Updated connection
        """
        query = None
        if options and options.only_if_exists:
            query = {"only_if_exists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/connections/{connection_id}",
            query=query,
            body=request,
            out_type=Connection,
        )

    def delete(self, connection_id: str) -> None:
        """Delete a connection.

        Args:
            connection_id: Connection ID
        """
        self._doer.do(
            "DELETE", f"/v3/jobs/{self._job_id}/connections/{connection_id}"
        )

    def connection(self, connection_id: str) -> ConnectionScope:
        """Get a scoped client for a specific connection.

        Args:
            connection_id: Connection ID

        Returns:
            Scoped connection client
        """
        return ConnectionScope(self._doer, self._job_id, connection_id)
