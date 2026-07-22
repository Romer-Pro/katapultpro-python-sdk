"""Connections domain client."""

from katapultpro.connections.client import ConnectionsClient, ConnectionScope
from katapultpro.connections.types import (
    Breakpoints,
    Connection,
    CreateConnectionRequest,
    EmbeddedSection,
    UpdateConnectionOptions,
    UpdateConnectionRequest,
)

__all__ = [
    "Breakpoints",
    "Connection",
    "ConnectionScope",
    "ConnectionsClient",
    "CreateConnectionRequest",
    "EmbeddedSection",
    "UpdateConnectionOptions",
    "UpdateConnectionRequest",
]
