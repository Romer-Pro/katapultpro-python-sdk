"""Types for the Photos API."""

from typing import Any

from pydantic import BaseModel, Field

from katapultpro.shared import PhotoAssociationValue, PixelSelection


class GetPhotoURLOptions(BaseModel):
    """Optional query parameters for :meth:`PhotosClient.get_url`.

    Server defaults: ``file_size="full"``, ``file_type="webp"``.
    """

    # Image size variant (e.g. "full", "extra_large", "large", "small", "tiny").
    file_size: str | None = None
    # Image file type (e.g. "webp", "jpeg").
    file_type: str | None = None


class PhotoURLResponse(BaseModel):
    """Response for :meth:`PhotosClient.get_url` — a signed, time-limited (7 day) URL."""

    url: str


class StickAlignError(BaseModel):
    """Error from stick alignment."""

    message: str | None = None
    code: str | None = None


class StickAlignAlt(BaseModel):
    """Alternative stick alignment result."""

    a: float | None = Field(None, alias="A")
    b: float | None = Field(None, alias="B")
    c: float | None = Field(None, alias="C")
    a_d: float | None = Field(None, alias="aD")
    b_d: float | None = Field(None, alias="bD")
    c_d: float | None = Field(None, alias="cD")
    d_d: float | None = Field(None, alias="dD")
    error: float | None = Field(None, alias="Error")

    model_config = {"populate_by_name": True}


class StickAlign(BaseModel):
    """Stick alignment calibration data."""

    a: float | None = Field(None, alias="A")
    b: float | None = Field(None, alias="B")
    c: float | None = Field(None, alias="C")
    a_d: float | None = Field(None, alias="aD")
    b_d: float | None = Field(None, alias="bD")
    c_d: float | None = Field(None, alias="cD")
    d_d: float | None = Field(None, alias="dD")
    error: float | None = Field(None, alias="Error")
    height: int | None = None
    width: int | None = None
    stick_bottom_x: float | None = Field(None, alias="stickBottomX")
    stick_bottom_y: float | None = Field(None, alias="stickBottomY")
    stick_top_x: float | None = Field(None, alias="stickTopX")
    stick_top_y: float | None = Field(None, alias="stickTopY")
    type: str | None = None  # "flat"
    error_messages: list[StickAlignError] | None = Field(None, alias="errorMessages")
    other_aligns: list[StickAlignAlt] | None = Field(None, alias="otherAligns")

    model_config = {"populate_by_name": True}


class AnchorCalibration(BaseModel):
    """Anchor calibration data."""

    routine_instance_id: str | None = Field(None, alias="routineInstanceId")
    score: float | None = None
    height: float | None = None  # Decimal feet
    pixel_selection: list[PixelSelection] | None = Field(None, alias="pixelSelection")

    model_config = {"populate_by_name": True}


class PoleTopMeasurement(BaseModel):
    """Pole top measurement data."""

    measured_height: float | None = Field(None, alias="measuredHeight")  # Inches
    routine_instance_id: str | None = Field(None, alias="routineInstanceId")
    pixel_selection: list[PixelSelection] | None = Field(None, alias="pixelSelection")
    pole_top_extension: bool | None = Field(None, alias="poleTopExtension")

    model_config = {"populate_by_name": True}


class WireMeasurement(BaseModel):
    """Wire measurement data."""

    measured_height: float | None = Field(None, alias="measuredHeight")  # Inches
    trace: str | None = None  # Trace ID
    pixel_selection: list[PixelSelection] | None = Field(None, alias="pixelSelection")

    model_config = {"populate_by_name": True}


class PhotofirstData(BaseModel):
    """Photofirst measurement data from photo analysis."""

    editors: dict[str, int] | None = None  # user ID -> timestamp
    anchor_calibration: dict[str, AnchorCalibration] | None = Field(
        None, alias="anchorCalibration"
    )
    pole_height: dict[str, bool] | None = Field(None, alias="poleHeight")
    pole_top: dict[str, PoleTopMeasurement] | None = Field(None, alias="poleTop")
    wire: dict[str, WireMeasurement] | None = None

    model_config = {"populate_by_name": True}


class Photo(BaseModel):
    """Katapult Pro photo."""

    id: str
    associated_locations: dict[str, str] | None = Field(
        None, alias="associatedLocations"
    )  # entity ID -> "node" | "section"
    camera_id: str | None = Field(None, alias="cameraID")
    camera_make: str | None = Field(None, alias="cameraMake")
    camera_model: str | None = Field(None, alias="cameraModel")
    camera_serial_number: str | None = Field(None, alias="cameraSerialNumber")
    date_taken: int | None = Field(None, alias="dateTaken")  # Unix timestamp
    f_number: float | None = Field(None, alias="fNumber")
    focal_length: float | None = Field(None, alias="focalLength")
    shutter_speed: float | None = Field(None, alias="shutterSpeed")
    filename: str | None = None
    lens: str | None = None
    name_date: str | None = Field(None, alias="nameDate")
    orientation: int | None = None
    image_height: int | None = Field(None, alias="imageHeight")
    image_width: int | None = Field(None, alias="imageWidth")
    iso: int | None = Field(None, alias="ISO")
    original_size: int | None = Field(None, alias="originalSize")  # Bytes
    photofirst_data: PhotofirstData | None = Field(None, alias="photofirstData")
    status: str | None = None  # "upload_complete"
    stick_align: StickAlign | None = Field(None, alias="stickAlign")
    synced_time: int | None = Field(None, alias="syncedTime")
    upload_date: int | None = Field(None, alias="uploadDate")
    uploaded_by: str | None = Field(None, alias="uploadedBy")
    vignetting_correction: str | None = Field(None, alias="vignettingCorrection")
    vignetting_correction_2: str | None = Field(None, alias="vignettingCorrection2")

    model_config = {"populate_by_name": True}


class AssociatePhotoRequest(BaseModel):
    """Request to associate a photo with an entity."""

    node_id: str | None = None
    section_id: str | None = None
    connection_id: str | None = None
    association_value: PhotoAssociationValue | None = None


class PhotoElementContext(BaseModel):
    """Context for a photo element."""

    node_id: str | None = None
    section_id: str | None = None


class PhotoElement(BaseModel):
    """Photo element (measurement annotation)."""

    id: str
    element_type: str | None = Field(None, alias="elementType")
    manual_height: str | None = Field(None, alias="manualHeight")
    routine_instance_id: str | None = Field(None, alias="routineInstanceId")
    trace: str | None = None
    pixel_selection: list[PixelSelection] | None = Field(None, alias="pixelSelection")
    measured_height: float | None = Field(None, alias="measuredHeight")
    pole_top_extension: bool | None = Field(None, alias="poleTopExtension")
    context: PhotoElementContext | None = None
    attributes: dict[str, Any] | None = None
    parent_id: str | None = Field(None, alias="parentId")
    trace_id: str | None = Field(None, alias="traceId")

    model_config = {"populate_by_name": True}


class CreatePhotoElementRequest(BaseModel):
    """Request to create a photo element."""

    element_type: str
    pixel_selection: list[PixelSelection] | None = None
    measured_height: float | None = None
    trace_id: str | None = None
    attributes: dict[str, Any] | None = None


class UpdatePhotoElementRequest(BaseModel):
    """Request to update a photo element."""

    element_type: str | None = None
    pixel_selection: list[PixelSelection] | None = None
    measured_height: float | None = None
    trace_id: str | None = None
    attributes: dict[str, Any] | None = None


class UpdatePhotoElementOptions(BaseModel):
    """Options for updating a photo element."""

    only_if_exists: bool = False


class PhotoCalibrationAnchor(BaseModel):
    """Photo calibration anchor."""

    id: str
    pixel_selection: list[PixelSelection] | None = Field(None, alias="pixelSelection")
    height: float | None = None  # Decimal feet
    routine_instance_id: str | None = Field(None, alias="routineInstanceId")
    score: str | None = None

    model_config = {"populate_by_name": True}


class CreatePhotoAnchorRequest(BaseModel):
    """Request to create a photo calibration anchor."""

    pixel_selection: list[PixelSelection] | None = None
    height: float | None = None
    routine_instance_id: str | None = None


class UpdatePhotoAnchorRequest(BaseModel):
    """Request to update a photo calibration anchor."""

    pixel_selection: list[PixelSelection] | None = None
    height: float | None = None
    routine_instance_id: str | None = None


class UpdatePhotoAnchorOptions(BaseModel):
    """Options for updating a photo calibration anchor."""

    only_if_exists: bool = False
