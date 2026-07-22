"""Types for the Nodes API."""

from typing import Any

from pydantic import BaseModel

from katapultpro.shared import (
    CreatedInfo,
    EntityAttributeList,
    PhotoAssociationMap,
    PhotoAssociationQuery,
)


class Node(BaseModel):
    """Katapult Pro node (pole/structure).

    ``last_updated`` is present when available — it is the ordering key used by
    :attr:`ListNodesOptions.last_updated`, returned as an ISO-8601 date/time.
    """

    id: str
    button: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    created: CreatedInfo | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    photos: PhotoAssociationMap | None = None
    last_updated: str | None = None


class CreateNodeRequest(BaseModel):
    """Request to create a new node."""

    latitude: float
    longitude: float
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateNodeRequest(BaseModel):
    """Request to update an existing node."""

    latitude: float | None = None
    longitude: float | None = None
    remove_attributes: list[str] | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateNodeOptions(BaseModel):
    """Options for updating a node."""

    only_if_exists: bool = False


class UploadNodePhotoOptions(BaseModel):
    """Options for uploading a photo to a node."""

    association_value: PhotoAssociationQuery | None = None


class ListNodesOptions(BaseModel):
    """Optional query parameters for :meth:`NodesClient.list`.

    Results are ordered by ``last_updated`` descending; use ``last_updated``
    to fetch only nodes changed after a given time and ``limit`` to cap results.
    """

    # ISO-8601 date/time; return only nodes updated strictly after this time.
    last_updated: str | None = None
    # Maximum number of records to return (positive integer, no upper cap).
    limit: int | None = None
