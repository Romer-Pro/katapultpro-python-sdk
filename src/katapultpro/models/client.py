"""Models API client."""

from typing import Any

from katapultpro._internal.request import Doer
from katapultpro.models.types import GetModelOptions


class ModelsClient:
    """Client for the Models API.

    Provides the caller's available model keys/options and the model data
    itself. See the API reference:
    https://github.com/KatapultDevelopment/katapult-pro-api-documentation/blob/main/v3/reference/models.md
    """

    def __init__(self, doer: Doer) -> None:
        self._doer = doer

    def list(self) -> dict[str, Any]:
        """Return the caller's available model keys/options.

        Endpoint: ``GET /v3/models`` (token cost: 100).
        """
        result = self._doer.do("GET", "/v3/models")
        return result if isinstance(result, dict) else {}

    def get(
        self, model_key: str, options: GetModelOptions | None = None
    ) -> dict[str, Any]:
        """Return model data for ``model_key``.

        Pass ``options.paths`` to request specific sub-paths (maximum 10). An
        empty ``paths`` list requests the full model, which is restricted to
        callers with extended API access.

        Endpoint: ``GET /v3/models/{modelKey}`` — 9900 tokens full, 1000/path partial.
        """
        query: dict[str, str] | None = None
        if options is not None and options.paths:
            query = {"paths": ",".join(options.paths)}
        result = self._doer.do("GET", f"/v3/models/{model_key}", query=query)
        return result if isinstance(result, dict) else {}
