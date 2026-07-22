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

    # Tenant-wide resources
    models = client.list_models()
    users = client.list_users()
    audit = client.company("company-id").list_tracked_actions()
    ```
"""

from katapultpro._internal.envelope import Meta
from katapultpro._internal.ratelimit import DEFAULT_RATE_LIMIT_INTERVAL
from katapultpro.client import Client, JobScope
from katapultpro.companies import (
    ActionModelAction,
    ActionModelGroup,
    ActionSource,
    CompaniesClient,
    ListTrackedActionsOptions,
    TrackedActionRecord,
)
from katapultpro.connections import (
    Breakpoints,
    Connection,
    ConnectionsClient,
    ConnectionScope,
    CreateConnectionRequest,
    EmbeddedSection,
    UpdateConnectionOptions,
    UpdateConnectionRequest,
)
from katapultpro.errors import (
    APIError,
    AuthErrorType,
    ErrorType,
    KatapultProError,
    MissingAPIKeyError,
)
from katapultpro.jobs import (
    CreateJobRequest,
    GetJobOptions,
    Job,
    JobPath,
    JobsClient,
    JobStatus,
    ListJobsOptions,
    UpdateJobRequest,
)
from katapultpro.models import GetModelOptions, ModelsClient
from katapultpro.nodes import (
    CreateNodeRequest,
    ListNodesOptions,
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
    GetPhotoURLOptions,
    Photo,
    PhotoCalibrationAnchor,
    PhotoElement,
    PhotoElementContext,
    PhotofirstData,
    PhotosClient,
    PhotoScope,
    PhotoURLResponse,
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
from katapultpro.users import (
    SetUserActiveStateRequest,
    User,
    UserActiveState,
    UserActiveStatePage,
    UserActiveStateSource,
    UserListItem,
    UsersClient,
)

__version__ = "0.2.0"

__all__ = [
    # Client
    "Client",
    "JobScope",
    "DEFAULT_RATE_LIMIT_INTERVAL",
    # Errors
    "APIError",
    "AuthErrorType",
    "ErrorType",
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
    "ListJobsOptions",
    "UpdateJobRequest",
    # Nodes
    "CreateNodeRequest",
    "ListNodesOptions",
    "Node",
    "NodeScope",
    "NodesClient",
    "UpdateNodeOptions",
    "UpdateNodeRequest",
    "UploadNodePhotoOptions",
    # Connections
    "Breakpoints",
    "Connection",
    "ConnectionScope",
    "ConnectionsClient",
    "CreateConnectionRequest",
    "EmbeddedSection",
    "UpdateConnectionOptions",
    "UpdateConnectionRequest",
    # Sections
    "CreateSectionRequest",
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
    "GetPhotoURLOptions",
    "Photo",
    "PhotoCalibrationAnchor",
    "PhotoElement",
    "PhotoElementContext",
    "PhotofirstData",
    "PhotoScope",
    "PhotosClient",
    "PhotoURLResponse",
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
    # Models
    "GetModelOptions",
    "ModelsClient",
    # Users
    "SetUserActiveStateRequest",
    "User",
    "UserActiveState",
    "UserActiveStatePage",
    "UserActiveStateSource",
    "UserListItem",
    "UsersClient",
    # Companies
    "ActionModelAction",
    "ActionModelGroup",
    "ActionSource",
    "CompaniesClient",
    "ListTrackedActionsOptions",
    "TrackedActionRecord",
]
