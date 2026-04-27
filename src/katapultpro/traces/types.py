"""Types for the Traces API."""

from typing import Any

from pydantic import BaseModel

# TraceItem: element_type -> element_id -> True
# Maps photo elements to their types
TraceItem = dict[str, dict[str, bool]]


class Trace(BaseModel):
    """Katapult Pro trace (wire/cable path)."""

    id: str
    trace_type: str | None = None  # e.g., "cable"
    cable_type: str | None = None  # e.g., "Telco Com"
    company: str | None = None  # e.g., "Brightspeed"
    label: str | None = None
    items: dict[str, TraceItem] | None = None  # photo_id -> TraceItem
    attributes: dict[str, Any] | None = None


class CreateTraceRequest(BaseModel):
    """Request to create a new trace."""

    trace_type: str
    attributes: dict[str, Any] | None = None


class UpdateTraceRequest(BaseModel):
    """Request to update an existing trace."""

    trace_type: str | None = None
    attributes: dict[str, Any] | None = None


class UpdateTraceOptions(BaseModel):
    """Options for updating a trace."""

    only_if_exists: bool = False
