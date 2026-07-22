"""Photos API client."""

from typing import BinaryIO

from katapultpro._internal.request import Doer
from katapultpro.photos.types import (
    AssociatePhotoRequest,
    CreatePhotoAnchorRequest,
    CreatePhotoElementRequest,
    GetPhotoURLOptions,
    Photo,
    PhotoCalibrationAnchor,
    PhotoElement,
    PhotoURLResponse,
    UpdatePhotoAnchorOptions,
    UpdatePhotoAnchorRequest,
    UpdatePhotoElementOptions,
    UpdatePhotoElementRequest,
)


def _get_photo_url(
    doer: Doer, job_id: str, photo_id: str, options: GetPhotoURLOptions | None
) -> str:
    """Fetch a signed download URL for a photo (7 day expiration)."""
    path = f"/v3/jobs/{job_id}/photos/{photo_id}/url"
    query: dict[str, str] | None = None
    if options is not None:
        query = {}
        if options.file_size:
            query["file_size"] = options.file_size
        if options.file_type:
            query["file_type"] = options.file_type
        if not query:
            query = None
    resp = doer.do("GET", path, query=query, out_type=PhotoURLResponse)
    return resp.url


class ElementsClient:
    """Client for photo elements within a photo scope."""

    def __init__(self, doer: Doer, job_id: str, photo_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._photo_id = photo_id

    def list(self) -> list[PhotoElement]:
        """List all elements for the photo.

        Returns:
            List of photo elements
        """
        result = self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/photo_elements",
            out_type=PhotoElement,
        )
        return result if isinstance(result, list) else []

    def get(self, element_id: str) -> PhotoElement:
        """Get a specific element.

        Args:
            element_id: Element ID

        Returns:
            Element details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/photo_elements/{element_id}",
            out_type=PhotoElement,
        )

    def create(self, request: CreatePhotoElementRequest) -> PhotoElement:
        """Create a new element.

        Args:
            request: Element creation parameters

        Returns:
            Created element
        """
        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/photo_elements",
            body=request,
            out_type=PhotoElement,
        )

    def update(
        self,
        element_id: str,
        request: UpdatePhotoElementRequest,
        options: UpdatePhotoElementOptions | None = None,
    ) -> PhotoElement:
        """Update an existing element.

        Args:
            element_id: Element ID
            request: Update parameters
            options: Update options

        Returns:
            Updated element
        """
        query = None
        if options and options.only_if_exists:
            query = {"onlyIfExists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/photo_elements/{element_id}",
            query=query,
            body=request,
            out_type=PhotoElement,
        )

    def delete(self, element_id: str) -> None:
        """Delete an element.

        Args:
            element_id: Element ID
        """
        self._doer.do(
            "DELETE",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/photo_elements/{element_id}",
        )


class AnchorsClient:
    """Client for photo calibration anchors within a photo scope."""

    def __init__(self, doer: Doer, job_id: str, photo_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._photo_id = photo_id

    def list(self) -> list[PhotoCalibrationAnchor]:
        """List all anchors for the photo.

        Returns:
            List of calibration anchors
        """
        result = self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/calibration_anchors",
            out_type=PhotoCalibrationAnchor,
        )
        return result if isinstance(result, list) else []

    def get(self, anchor_id: str) -> PhotoCalibrationAnchor:
        """Get a specific anchor.

        Args:
            anchor_id: Anchor ID

        Returns:
            Anchor details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/calibration_anchors/{anchor_id}",
            out_type=PhotoCalibrationAnchor,
        )

    def create(self, request: CreatePhotoAnchorRequest) -> PhotoCalibrationAnchor:
        """Create a new anchor.

        Args:
            request: Anchor creation parameters

        Returns:
            Created anchor
        """
        return self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/calibration_anchors",
            body=request,
            out_type=PhotoCalibrationAnchor,
        )

    def update(
        self,
        anchor_id: str,
        request: UpdatePhotoAnchorRequest,
        options: UpdatePhotoAnchorOptions | None = None,
    ) -> PhotoCalibrationAnchor:
        """Update an existing anchor.

        Args:
            anchor_id: Anchor ID
            request: Update parameters
            options: Update options

        Returns:
            Updated anchor
        """
        query = None
        if options and options.only_if_exists:
            query = {"onlyIfExists": "true"}

        return self._doer.do(
            "PUT",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/calibration_anchors/{anchor_id}",
            query=query,
            body=request,
            out_type=PhotoCalibrationAnchor,
        )

    def delete(self, anchor_id: str) -> None:
        """Delete an anchor.

        Args:
            anchor_id: Anchor ID
        """
        self._doer.do(
            "DELETE",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/calibration_anchors/{anchor_id}",
        )


class PhotoScope:
    """Scoped client for operations on a specific photo."""

    def __init__(self, doer: Doer, job_id: str, photo_id: str) -> None:
        self._doer = doer
        self._job_id = job_id
        self._photo_id = photo_id

    @property
    def photo_id(self) -> str:
        """Get the photo ID for this scope."""
        return self._photo_id

    def get(self) -> Photo:
        """Get photo details.

        Returns:
            Photo details
        """
        return self._doer.do(
            "GET",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}",
            out_type=Photo,
        )

    def associate(self, request: AssociatePhotoRequest) -> None:
        """Associate the photo with an entity.

        Args:
            request: Association parameters
        """
        self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/photos/{self._photo_id}/associate",
            body=request,
        )

    def get_url(self, options: GetPhotoURLOptions | None = None) -> str:
        """Get a signed, time-limited (7 day) download URL for the photo image.

        Server defaults: ``file_size="full"``, ``file_type="webp"``.

        Args:
            options: Optional size / file type overrides.

        Returns:
            Signed URL string.
        """
        return _get_photo_url(self._doer, self._job_id, self._photo_id, options)

    def elements(self) -> ElementsClient:
        """Get the elements client for this photo.

        Returns:
            Elements client
        """
        return ElementsClient(self._doer, self._job_id, self._photo_id)

    def anchors(self) -> AnchorsClient:
        """Get the anchors client for this photo.

        Returns:
            Anchors client
        """
        return AnchorsClient(self._doer, self._job_id, self._photo_id)


class PhotosClient:
    """Client for the Photos API within a job scope.

    Provides methods for listing, uploading, and managing photos.
    """

    def __init__(self, doer: Doer, job_id: str) -> None:
        """Initialize photos client.

        Args:
            doer: Request executor
            job_id: Parent job ID
        """
        self._doer = doer
        self._job_id = job_id

    def list(self) -> list[Photo]:
        """List all photos in the job.

        Returns:
            List of photos
        """
        result = self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/photos", out_type=Photo
        )
        return result if isinstance(result, list) else []

    def get(self, photo_id: str) -> Photo:
        """Get a specific photo.

        Args:
            photo_id: Photo ID

        Returns:
            Photo details
        """
        return self._doer.do(
            "GET", f"/v3/jobs/{self._job_id}/photos/{photo_id}", out_type=Photo
        )

    def upload(self, image_data: BinaryIO) -> Photo:
        """Upload a new photo.

        Args:
            image_data: Image file data

        Returns:
            Created photo
        """
        return self._doer.do_with_body(
            "POST",
            f"/v3/jobs/{self._job_id}/photos",
            content_type="image/jpeg",
            body=image_data,
            out_type=Photo,
        )

    def associate(self, photo_id: str, request: AssociatePhotoRequest) -> None:
        """Associate a photo with an entity.

        Args:
            photo_id: Photo ID
            request: Association parameters
        """
        self._doer.do(
            "POST",
            f"/v3/jobs/{self._job_id}/photos/{photo_id}/associate",
            body=request,
        )

    def get_url(
        self, photo_id: str, options: GetPhotoURLOptions | None = None
    ) -> str:
        """Get a signed, time-limited (7 day) download URL for the photo image.

        Server defaults: ``file_size="full"``, ``file_type="webp"``.

        Args:
            photo_id: Photo ID.
            options: Optional size / file type overrides.

        Returns:
            Signed URL string.
        """
        return _get_photo_url(self._doer, self._job_id, photo_id, options)

    def photo(self, photo_id: str) -> PhotoScope:
        """Get a scoped client for a specific photo.

        Args:
            photo_id: Photo ID

        Returns:
            Scoped photo client
        """
        return PhotoScope(self._doer, self._job_id, photo_id)
