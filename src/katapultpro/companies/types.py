"""Types for the Companies API.

Both companies endpoints scope to your own company; requests for a
``company_id`` that does not match your active user group return
``ErrorType.FORBIDDEN``.
See ``reference/companies.md`` in the Katapult Pro API docs.
"""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel


class ActionSource(StrEnum):
    """Which client recorded a tracked action."""

    DESKTOP = "desktop"
    MOBILE = "mobile"
    API = "api"


class TrackedActionRecord(BaseModel):
    """One tracked-action row.

    Additional fields beyond those listed may be present per API deployment;
    they are accepted via ``extra="allow"``. ``timestamp`` is left as ``Any``
    because the underlying store's serialized form varies (Unix seconds or an
    object such as Firestore's ``{"_seconds": ..., "_nanoseconds": ...}``).
    """

    model_config = {"extra": "allow"}

    id: str | None = None
    job_id: str | None = None
    node_id: str | None = None
    uid: str | None = None
    user_group: str | None = None
    action_id: str | None = None
    action_name: str | None = None
    value: Any | None = None
    order: int | None = None
    timestamp: Any | None = None
    # Absent on older records that predate source tracking.
    source: ActionSource | None = None


class ActionModelAction(BaseModel):
    """A single action within an action-tracking group."""

    action_id: str | None = None
    action_name: str | None = None


class ActionModelGroup(BaseModel):
    """Groups related tracked actions in a company's action-tracking configuration."""

    id: str | None = None
    name: str | None = None
    actions: list[ActionModelAction] | None = None


class ListTrackedActionsOptions(BaseModel):
    """Optional query parameters for :meth:`CompaniesClient.list_tracked_actions`.

    All fields are optional and combine with AND. Results are newest first.
    """

    uid: str | None = None  # Filter by the user id that recorded the action.
    job_id: str | None = None
    action_id: str | None = None
    action_name: str | None = None
    value: str | None = None
    # Inclusive lower bound on timestamp. ISO-8601 or Unix seconds.
    start_time: str | None = None
    # Inclusive upper bound on timestamp. ISO-8601 or Unix seconds.
    end_time: str | None = None
    # Max records to return. Server caps at 200.
    limit: int | None = None
