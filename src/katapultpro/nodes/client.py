"""Nodes API client."""

from typing import TYPE_CHECKING, BinaryIO

from katapultpro._internal.request import Doer
from katapultpro.nodes.types import (
    CreateNodeRequest,
    ListNodesOptions,
    Node,
    UpdateNodeOptions,
    UpdateNodeRequest,
    UploadNodePhotoOptions,
)

if TYPE_CHECKING:
    from katapultpro.photos.types import Photo


class NodeScope:
    """Scoped client for operations on a specific node."""

    def __init__(self, doer: Doer, job_id: str, node_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._node_id = node_id

    @property
    def node_id(self) -> str:
        """Get the node ID for this scope."""
        return self._node_id

    def get(self) -> Node:
        """Get node details.

        Returns:
            Node details
        """
        return self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/nodes/{self._node_id}", out_type=Node
        )

    def update(
        self,
        request: UpdateNodeRequest,
        options: UpdateNodeOptions | None = None,
    ) -> Node:
        """Update the node.

        Args:
            request: Update parameters
            options: Update options

        Returns:
            Updated node
        """
        query = None
        if options and options.only_if_exists:
            query = {"onlyIfExists": "true"}

        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/nodes/{self._node_id}",
            query=query,
            body=request,
            out_type=Node,
        )

    def upload_photo(
        self,
        image_data: BinaryIO,
        options: UploadNodePhotoOptions | None = None,
    ) -> "Photo":
        """Upload a photo to the node.

        Args:
            image_data: Image file data
            options: Upload options

        Returns:
            Created photo
        """
        from katapultpro.photos.types import Photo

        query = None
        if options and options.association_value:
            query = {"association_value": options.association_value.value}

        return self._doer.do_with_body(
            "POST",
            f"/v3/jobs/{self._job_id}/nodes/{self._node_id}/photos",
            query=query,
            content_type="image/jpeg",
            body=image_data,
            out_type=Photo,
        )

    def delete(self) -> None:
        """Delete the node."""
        self._doer.do("DELETE", f"/v3/jobs/{self._job_id}/nodes/{self._node_id}")


class NodesClient:
    """Client for the Nodes API within a job scope.

    Provides methods for listing, creating, updating, and deleting nodes.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize nodes client.

        Args:
            doer: Request executor
            job_id: Parent job ID
        """
        self._doer = doer
        self._job_id = job_id

    def list(self, options: ListNodesOptions | None = None) -> list[Node]:
        """List all nodes in the job.

        Args:
            options: Optional filters — see :class:`ListNodesOptions`.

        Returns:
            List of nodes, ordered by ``last_updated`` descending.
        """
        query: dict[str, str] | None = None
        if options is not None:
            query = {}
            if options.last_updated:
                query["last_updated"] = options.last_updated
            if options.limit is not None and options.limit > 0:
                query["limit"] = str(options.limit)
            if not query:
                query = None

        result = self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/nodes", query=query, out_type=Node
        )
        return result if isinstance(result, list) else []

    def get(self, node_id: str) -> Node:
        """Get a specific node.

        Args:
            node_id: Node ID

        Returns:
            Node details
        """
        return self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/nodes/{node_id}", out_type=Node
        )

    def create(self, request: CreateNodeRequest) -> Node:
        """Create a new node.

        Args:
            request: Node creation parameters

        Returns:
            Created node
        """
        return self._doer.do(
            "POST", f"/v3/jobs/{self._job_id}/nodes", body=request, out_type=Node
        )

    def update(
        self,
        node_id: str,
        request: UpdateNodeRequest,
        options: UpdateNodeOptions | None = None,
    ) -> Node:
        """Update an existing node.

        Args:
            node_id: Node ID
            request: Update parameters
            options: Update options

        Returns:
            Updated node
        """
        query = None
        if options and options.only_if_exists:
            query = {"onlyIfExists": "true"}

        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/nodes/{node_id}",
            query=query,
            body=request,
            out_type=Node,
        )

    def upload_photo(
        self,
        node_id: str,
        image_data: BinaryIO,
        options: UploadNodePhotoOptions | None = None,
    ) -> "Photo":
        """Upload a photo to a node.

        Args:
            node_id: Node ID
            image_data: Image file data
            options: Upload options

        Returns:
            Created photo
        """
        from katapultpro.photos.types import Photo

        query = None
        if options and options.association_value:
            query = {"association_value": options.association_value.value}

        return self._doer.do_with_body(
            "POST",
            f"/v3/jobs/{self._job_id}/nodes/{node_id}/photos",
            query=query,
            content_type="image/jpeg",
            body=image_data,
            out_type=Photo,
        )

    def delete(self, node_id: str) -> None:
        """Delete a node.

        Args:
            node_id: Node ID
        """
        self._doer.do("DELETE", f"/v3/jobs/{self._job_id}/nodes/{node_id}")

    def node(self, node_id: str) -> NodeScope:
        """Get a scoped client for a specific node.

        Args:
            node_id: Node ID

        Returns:
            Scoped node client
        """
        return NodeScope(self._doer, self._job_id, node_id)
