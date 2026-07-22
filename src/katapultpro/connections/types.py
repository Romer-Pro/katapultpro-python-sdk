"""Types for the Connections API."""

from typing import Any

from pydantic import BaseModel

from katapultpro.shared import (
    CreatedInfo,
    EntityAttributeList,
    PhotoAssociationMap,
)

# Polyline geometry between two endpoint nodes — array of [latitude, longitude] pairs.
Breakpoints = list[list[float]]


class EmbeddedSection(BaseModel):
    """Section embedded in a connection response."""

    created: CreatedInfo | None = None
    latitude: float | None = None
    longitude: float | None = None
    multi_attributes: EntityAttributeList | None = None
    photos: PhotoAssociationMap | None = None


class Connection(BaseModel):
    """Katapult Pro connection (span between nodes).

    ``breakpoints`` is optional polyline geometry between the two endpoint
    nodes: an array of ``[latitude, longitude]`` pairs.
    """

    id: str
    node_id_1: str | None = None
    node_id_2: str | None = None
    button: str | None = None
    created: CreatedInfo | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    breakpoints: Breakpoints | None = None
    sections: dict[str, EmbeddedSection] | None = None
    photos: PhotoAssociationMap | None = None


class CreateConnectionRequest(BaseModel):
    """Request to create a new connection.

    ``breakpoints`` is optional polyline geometry between the two nodes.
    Omit or leave empty for none.
    """

    node_id_1: str
    node_id_2: str
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    breakpoints: Breakpoints | None = None


class UpdateConnectionRequest(BaseModel):
    """Request to update an existing connection.

    ``breakpoints`` uses tri-state semantics to match the API:

    * Field unset (default) — omit; leave existing geometry unchanged.
    * Field set to an empty list ``[]`` — clear the geometry on the server.
    * Field set to a populated list — replace the geometry.

    Note that pydantic + ``exclude_none`` treats ``None`` the same as unset,
    so use ``[]`` (not ``None``) to explicitly clear existing geometry.
    """

    node_id_1: str | None = None
    node_id_2: str | None = None
    remove_attributes: list[str] | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    breakpoints: Breakpoints | None = None


class UpdateConnectionOptions(BaseModel):
    """Options for updating a connection."""

    only_if_exists: bool = False
