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
    """Katapult Pro node (pole/structure)."""

    id: str
    button: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    created: CreatedInfo | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    photos: PhotoAssociationMap | None = None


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
