"""Types for the Models API.

Model payloads are arbitrary JSON blobs whose shape depends on the caller's
Katapult configuration — the SDK returns them as ``dict[str, Any]``.
See ``reference/models.md`` in the Katapult Pro API docs.
"""

from pydantic import BaseModel


class GetModelOptions(BaseModel):
    """Optional query parameters for :meth:`ModelsClient.get`.

    When ``paths`` is unset (or empty) the full model is requested. Full-model
    requests require extended API access and are disabled in production —
    production callers must always pass ``paths``. Maximum 10 paths per request.
    """

    paths: list[str] | None = None
