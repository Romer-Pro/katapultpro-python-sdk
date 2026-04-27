"""Katapult Pro Python SDK.

A Python client for the Katapult Pro API v3.

Example usage:
    ```python
    from katapultpro import Client

    # Create client
    client = Client(api_key="your-api-key")

    # List all jobs
    jobs = client.list_jobs()

    # Use scoped access (recommended)
    scope = client.job("job-123")
    nodes = scope.nodes().list()
    connections = scope.connections().list()
    photos = scope.photos().list()
    traces = scope.traces().list()

    # Nested scoping
    section = (
        client.job("job-123")
        .connections()
        .connection("conn-456")
        .sections()
        .section("section-789")
        .get()
    )

    # Photo elements and anchors
    elements = client.job("job-123").photos().photo("photo-id").elements().list()
    anchors = client.job("job-123").photos().photo("photo-id").anchors().list()
    ```
"""

from katapultpro._internal.envelope import Meta
from katapultpro._internal.ratelimit import DEFAULT_RATE_LIMIT_INTERVAL
from katapultpro.client import Client, JobScope
from katapultpro.connections import (
    Connection,
    ConnectionsClient,
    ConnectionScope,
    CreateConnectionRequest,
    EmbeddedSection,
    UpdateConnectionOptions,
    UpdateConnectionRequest,
)
from katapultpro.errors import APIError, KatapultProError, MissingAPIKeyError
from katapultpro.jobs import (
    CreateJobRequest,
    GetJobOptions,
    Job,
    JobPath,
    JobsClient,
    JobStatus,
    UpdateJobRequest,
)
from katapultpro.nodes import (
    CreateNodeRequest,
    Node,
    NodesClient,
    NodeScope,
    UpdateNodeOptions,
    UpdateNodeRequest,
    UploadNodePhotoOptions,
)
from katapultpro.photos import (
    AnchorCalibration,
    AnchorsClient,
    AssociatePhotoRequest,
    CreatePhotoAnchorRequest,
    CreatePhotoElementRequest,
    ElementsClient,
    Photo,
    PhotoCalibrationAnchor,
    PhotoElement,
    PhotoElementContext,
    PhotofirstData,
    PhotosClient,
    PhotoScope,
    PoleTopMeasurement,
    StickAlign,
    StickAlignAlt,
    StickAlignError,
    UpdatePhotoAnchorOptions,
    UpdatePhotoAnchorRequest,
    UpdatePhotoElementOptions,
    UpdatePhotoElementRequest,
    WireMeasurement,
)
from katapultpro.sections import (
    CreateSectionRequest,
    JobSectionsClient,
    Section,
    SectionsClient,
    SectionScope,
    UpdateSectionOptions,
    UpdateSectionRequest,
    UploadSectionPhotoOptions,
)
from katapultpro.shared import (
    CreatedInfo,
    EntityAttributeList,
    PhotoAssociationMap,
    PhotoAssociationQuery,
    PhotoAssociationValue,
    PixelSelection,
)
from katapultpro.traces import (
    CreateTraceRequest,
    Trace,
    TraceItem,
    TracesClient,
    UpdateTraceOptions,
    UpdateTraceRequest,
)

__version__ = "0.1.0"

__all__ = [
    # Client
    "Client",
    "JobScope",
    "DEFAULT_RATE_LIMIT_INTERVAL",
    # Errors
    "APIError",
    "KatapultProError",
    "MissingAPIKeyError",
    # Metadata
    "Meta",
    # Shared types
    "CreatedInfo",
    "EntityAttributeList",
    "PhotoAssociationMap",
    "PhotoAssociationQuery",
    "PhotoAssociationValue",
    "PixelSelection",
    # Jobs
    "CreateJobRequest",
    "GetJobOptions",
    "Job",
    "JobPath",
    "JobsClient",
    "JobStatus",
    "UpdateJobRequest",
    # Nodes
    "CreateNodeRequest",
    "Node",
    "NodeScope",
    "NodesClient",
    "UpdateNodeOptions",
    "UpdateNodeRequest",
    "UploadNodePhotoOptions",
    # Connections
    "Connection",
    "ConnectionScope",
    "ConnectionsClient",
    "CreateConnectionRequest",
    "EmbeddedSection",
    "UpdateConnectionOptions",
    "UpdateConnectionRequest",
    # Sections
    "CreateSectionRequest",
    "JobSectionsClient",
    "Section",
    "SectionScope",
    "SectionsClient",
    "UpdateSectionOptions",
    "UpdateSectionRequest",
    "UploadSectionPhotoOptions",
    # Photos
    "AnchorCalibration",
    "AnchorsClient",
    "AssociatePhotoRequest",
    "CreatePhotoAnchorRequest",
    "CreatePhotoElementRequest",
    "ElementsClient",
    "Photo",
    "PhotoCalibrationAnchor",
    "PhotoElement",
    "PhotoElementContext",
    "PhotofirstData",
    "PhotoScope",
    "PhotosClient",
    "PoleTopMeasurement",
    "StickAlign",
    "StickAlignAlt",
    "StickAlignError",
    "UpdatePhotoAnchorOptions",
    "UpdatePhotoAnchorRequest",
    "UpdatePhotoElementOptions",
    "UpdatePhotoElementRequest",
    "WireMeasurement",
    # Traces
    "CreateTraceRequest",
    "Trace",
    "TraceItem",
    "TracesClient",
    "UpdateTraceOptions",
    "UpdateTraceRequest",
]
