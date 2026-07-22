"""Sections domain client."""

from katapultpro.sections.client import SectionsClient, SectionScope
from katapultpro.sections.types import (
    CreateSectionRequest,
    Section,
    UpdateSectionOptions,
    UpdateSectionRequest,
    UploadSectionPhotoOptions,
)

__all__ = [
    "CreateSectionRequest",
    "Section",
    "SectionScope",
    "SectionsClient",
    "UpdateSectionOptions",
    "UpdateSectionRequest",
    "UploadSectionPhotoOptions",
]
