"""Sections API client."""

from typing import TYPE_CHECKING, BinaryIO

from katapultpro._internal.request import Doer
from katapultpro.sections.types import (
    CreateSectionRequest,
    Section,
    UpdateSectionOptions,
    UpdateSectionRequest,
    UploadSectionPhotoOptions,
)

if TYPE_CHECKING:
    from katapultpro.photos.types import Photo


class SectionScope:
    """Scoped client for operations on a specific section (connection-scoped)."""

    def __init__(
        self, doer: Doer, job_id: str, connection_id: str, section_key: str
    ) -> None:
        self._doer = doer
        self._job_id = job_id
        self._connection_id = connection_id
        self._section_key = section_key

    @property
    def section_key(self) -> str:
        """Get the section key for this scope."""
        return self._section_key

    def get(self) -> Section:
        """Get section details.

        Returns:
            Section details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{self._section_key}",
            out_type=Section,
        )

    def update(
        self,
        request: UpdateSectionRequest,
        options: UpdateSectionOptions | None = None,
    ) -> Section:
        """Update the section.

        Args:
            request: Update parameters
            options: Update options

        Returns:
            Updated section
        """
        query = None
        if options and options.only_if_exists:
            query = {"only_if_exists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{self._section_key}",
            query=query,
            body=request,
            out_type=Section,
        )

    def upload_photo(
        self,
        image_data: BinaryIO,
        options: UploadSectionPhotoOptions | None = None,
    ) -> "Photo":
        """Upload a photo to the section.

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
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{self._section_key}/photos",
            query=query,
            content_type="image/jpeg",
            body=image_data,
            out_type=Photo,
        )

    def delete(self) -> None:
        """Delete the section."""
        self._doer.do(
            "DELETE",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{self._section_key}",
        )


class SectionsClient:
    """Client for the Sections API within a connection scope.

    Provides methods for listing, creating, updating, and deleting sections.
    """

    def __init__(self, doer: Doer, job_id: str, connection_id: str) -> None:
        """Initialize sections client.

        Args:
            doer: Request executor
            job_id: Parent job ID
            connection_id: Parent connection ID
        """
        self._doer = doer
        self._job_id = job_id
        self._connection_id = connection_id

    def list(self) -> list[Section]:
        """List all sections in the connection.

        Returns:
            List of sections
        """
        result = self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections",
            out_type=Section,
        )
        return result if isinstance(result, list) else []

    def get(self, section_key: str) -> Section:
        """Get a specific section.

        Args:
            section_key: Section key

        Returns:
            Section details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{section_key}",
            out_type=Section,
        )

    def create(self, request: CreateSectionRequest) -> Section:
        """Create a new section.

        Args:
            request: Section creation parameters

        Returns:
            Created section
        """
        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections",
            body=request,
            out_type=Section,
        )

    def update(
        self,
        section_key: str,
        request: UpdateSectionRequest,
        options: UpdateSectionOptions | None = None,
    ) -> Section:
        """Update an existing section.

        Args:
            section_key: Section key
            request: Update parameters
            options: Update options

        Returns:
            Updated section
        """
        query = None
        if options and options.only_if_exists:
            query = {"only_if_exists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{section_key}",
            query=query,
            body=request,
            out_type=Section,
        )

    def upload_photo(
        self,
        section_key: str,
        image_data: BinaryIO,
        options: UploadSectionPhotoOptions | None = None,
    ) -> "Photo":
        """Upload a photo to a section.

        Args:
            section_key: Section key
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
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{section_key}/photos",
            query=query,
            content_type="image/jpeg",
            body=image_data,
            out_type=Photo,
        )

    def delete(self, section_key: str) -> None:
        """Delete a section.

        Args:
            section_key: Section key
        """
        self._doer.do(
            "DELETE",
            f"/v3/jobs/{self._job_id}/connections/{self._connection_id}/sections/{section_key}",
        )

    def section(self, section_key: str) -> SectionScope:
        """Get a scoped client for a specific section.

        Args:
            section_key: Section key

        Returns:
            Scoped section client
        """
        return SectionScope(
            self._doer, self._job_id, self._connection_id, section_key
        )


class JobSectionScope:
    """Scoped client for operations on a specific section (job-scoped)."""

    def __init__(self, doer: Doer, job_id: str, section_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._section_id = section_id

    @property
    def section_id(self) -> str:
        """Get the section ID for this scope."""
        return self._section_id

    def get(self) -> Section:
        """Get section details.

        Returns:
            Section details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/sections/{self._section_id}",
            out_type=Section,
        )


class JobSectionsClient:
    """Client for the Sections API at job level (when connection ID is unknown).

    Provides methods for accessing sections by their ID rather than connection path.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize job sections client.

        Args:
            doer: Request executor
            job_id: Parent job ID
        """
        self._doer = doer
        self._job_id = job_id

    def list(self) -> list[Section]:
        """List all sections in the job.

        Returns:
            List of sections
        """
        result = self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/sections",
            out_type=Section,
        )
        return result if isinstance(result, list) else []

    def get(self, section_id: str) -> Section:
        """Get a specific section.

        Args:
            section_id: Section ID

        Returns:
            Section details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/sections/{section_id}",
            out_type=Section,
        )

    def section(self, section_id: str) -> JobSectionScope:
        """Get a scoped client for a specific section.

        Args:
            section_id: Section ID

        Returns:
            Scoped section client
        """
        return JobSectionScope(self._doer, self._job_id, section_id)
