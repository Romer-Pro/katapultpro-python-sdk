"""Companies API client."""

from katapultpro._internal.request import Doer
from katapultpro.companies.types import (
    ActionModelGroup,
    ListTrackedActionsOptions,
    TrackedActionRecord,
)


class CompaniesClient:
    """Client for company-scoped API operations.

    ``company_id`` must match the caller's active user group; other companies
    return ``ErrorType.FORBIDDEN``.
    See https://github.com/KatapultDevelopment/katapult-pro-api-documentation/blob/main/v3/reference/companies.md
    """

    def __init__(self, doer: Doer, company_id: str) -> None:
        self._doer = doer
        self._company_id = company_id

    @property
    def company_id(self) -> str:
        """Get the scoped company id."""
        return self._company_id

    def list_tracked_actions(
        self, options: ListTrackedActionsOptions | None = None
    ) -> list[TrackedActionRecord]:
        """List tracked-action records, newest first. Filters combine with AND.

        Endpoint: ``GET /v3/companies/{company_id}/tracked_actions`` (token cost: 1).
        """
        query: dict[str, str] | None = None
        if options is not None:
            query = {}
            if options.uid:
                query["uid"] = options.uid
            if options.job_id:
                query["job_id"] = options.job_id
            if options.action_id:
                query["action_id"] = options.action_id
            if options.action_name:
                query["action_name"] = options.action_name
            if options.value:
                query["value"] = options.value
            if options.start_time:
                query["start_time"] = options.start_time
            if options.end_time:
                query["end_time"] = options.end_time
            if options.limit is not None and options.limit > 0:
                query["limit"] = str(options.limit)
            if not query:
                query = None

        result = self._doer.do(
            "GET",
            f"/v3/companies/{self._company_id}/tracked_actions",
            query=query,
            out_type=TrackedActionRecord,
        )
        return result if isinstance(result, list) else []

    def list_action_models(self) -> list[ActionModelGroup]:
        """Return the company's action-tracking configuration.

        Use the returned ``action_id`` / ``action_name`` values to filter
        :meth:`list_tracked_actions`.
        Endpoint: ``GET /v3/companies/{company_id}/action_models`` (token cost: 1).
        """
        result = self._doer.do(
            "GET",
            f"/v3/companies/{self._company_id}/action_models",
            out_type=ActionModelGroup,
        )
        return result if isinstance(result, list) else []
