"""Sections domain client."""

from katapultpro.sections.client import JobSectionsClient, SectionsClient, SectionScope
from katapultpro.sections.types import (
    CreateSectionRequest,
    Section,
    UpdateSectionOptions,
    UpdateSectionRequest,
    UploadSectionPhotoOptions,
)

__all__ = [
    "CreateSectionRequest",
    "JobSectionsClient",
    "Section",
    "SectionScope",
    "SectionsClient",
    "UpdateSectionOptions",
    "UpdateSectionRequest",
    "UploadSectionPhotoOptions",
]
