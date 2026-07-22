"""Types for the Users API.

See ``reference/users.md`` in the Katapult Pro API docs.
"""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel


class UserActiveStateSource(StrEnum):
    """Where an active-state update originated."""

    CLIENT = "client"
    API = "api"


class UserActiveStatePage(StrEnum):
    """Page ("map" or "photos") an active state applies to."""

    MAP = "map"
    PHOTOS = "photos"


class UserListItem(BaseModel):
    """Lightweight user record returned by :meth:`UsersClient.list`."""

    uid: str | None = None
    email: str | None = None
    name: dict[str, Any] | None = None  # Structured name; shape varies by tenant.
    last_active: int | None = None  # Unix epoch (ms).
    creation_date: int | None = None  # Unix epoch (ms).


class User(BaseModel):
    """Fuller user shape returned by :meth:`UsersClient.get`.

    Adds ``metadata`` (attributes) to :class:`UserListItem`.
    """

    uid: str | None = None
    email: str | None = None
    name: dict[str, Any] | None = None
    last_active: int | None = None
    creation_date: int | None = None
    metadata: dict[str, Any] | None = None


class UserActiveState(BaseModel):
    """A user's current active state.

    Returned by :meth:`UsersClient.get_active_state` and
    :meth:`UsersClient.set_active_state`. ``path`` always starts with
    ``jobs/{job_id}/``.
    """

    last_updated: int | None = None  # Unix epoch (ms).
    source: UserActiveStateSource | None = None
    path: str | None = None
    page: UserActiveStatePage | None = None


class SetUserActiveStateRequest(BaseModel):
    """Body for :meth:`UsersClient.set_active_state`.

    Both fields are required.
    """

    path: str
    page: UserActiveStatePage
