"""Types for the Sections API."""

from typing import Any

from pydantic import BaseModel

from katapultpro.shared import (
    CreatedInfo,
    EntityAttributeList,
    PhotoAssociationMap,
    PhotoAssociationQuery,
)


class Section(BaseModel):
    """Katapult Pro section (point along a connection)."""

    id: str
    key: str | None = None
    button: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    make_midpoint: bool | None = None
    created: CreatedInfo | None = None
    attributes: EntityAttributeList | None = None
    multi_attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None
    photos: PhotoAssociationMap | None = None


class CreateSectionRequest(BaseModel):
    """Request to create a new section."""

    make_midpoint: bool = False
    latitude: float | None = None
    longitude: float | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateSectionRequest(BaseModel):
    """Request to update an existing section."""

    latitude: float | None = None
    longitude: float | None = None
    remove_attributes: list[str] | None = None
    attributes: EntityAttributeList | None = None
    add_attributes: dict[str, Any] | None = None


class UpdateSectionOptions(BaseModel):
    """Options for updating a section."""

    only_if_exists: bool = False


class UploadSectionPhotoOptions(BaseModel):
    """Options for uploading a photo to a section."""

    association_value: PhotoAssociationQuery | None = None
