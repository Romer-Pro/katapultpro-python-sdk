"""Shared types used across domain clients."""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class CreatedInfo(BaseModel):
    """Metadata about entity creation."""

    method: str | None = None  # "desktop", "mobile"
    timestamp: int | None = None  # Unix milliseconds
    uid: str | None = None  # User ID


# EntityAttributeList: attribute_name -> instance_id -> value
EntityAttributeList = dict[str, dict[str, Any]]


class PhotoAssociation(BaseModel):
    """Photo association value."""

    association: bool | str  # true or "main"


# PhotoAssociationMap: photo_id -> PhotoAssociation
PhotoAssociationMap = dict[str, PhotoAssociation]


class PhotoAssociationValue(StrEnum):
    """Valid values for photo associations."""

    MAIN = "main"
    TRUE = "true"


class PhotoAssociationQuery(StrEnum):
    """Query parameter values for photo association."""

    MAIN = "main"
    TRUE = "true"


class PixelSelection(BaseModel):
    """Pixel selection coordinates (as percentages 0-100)."""

    percent_x: float = Field(alias="percentX")
    percent_y: float = Field(alias="percentY")

    model_config = {"populate_by_name": True}
