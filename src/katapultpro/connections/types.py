"""Types for the Connections API."""

from typing import Any

from pydantic import BaseModel

from katapultpro.shared import (
    CreatedInfo,
    EntityAttributeList,
    PhotoAssociationMap,
)


class EmbeddedSection(BaseModel):
    """Section embedded in a connection response."""

    created: CreatedInfo | None = None
    latitude: float | None = None
    longitude: float | None = None
    multi_attributes: EntityAttributeList | None = None
    photos: PhotoAssociationMap | None = None


class Connection(BaseModel):
    """Katapult Pro connection (span between nodes)."""

    id: str
    node_id_1: str | None = None
    node_id_2: str | None = None
    button: str | None = None
    created: CreatedInfo | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    sections: dict[str, EmbeddedSection] | None = None
    photos: PhotoAssociationMap | None = None


class CreateConnectionRequest(BaseModel):
    """Request to create a new connection."""

    node_id_1: str
    node_id_2: str
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateConnectionRequest(BaseModel):
    """Request to update an existing connection."""

    node_id_1: str | None = None
    node_id_2: str | None = None
    remove_attributes: list[str] | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateConnectionOptions(BaseModel):
    """Options for updating a connection."""

    only_if_exists: bool = False
