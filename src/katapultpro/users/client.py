"""Users API client."""

from katapultpro._internal.request import Doer
from katapultpro.users.types import (
    SetUserActiveStateRequest,
    User,
    UserActiveState,
    UserListItem,
)


class UsersClient:
    """Client for the Users API.

    See https://github.com/KatapultDevelopment/katapult-pro-api-documentation/blob/main/v3/reference/users.md
    """

    def __init__(self, doer: Doer) -> None:
        self._doer = doer

    def list(self) -> list[UserListItem]:
        """List all users (including external users) in the caller's active company.

        Requires the caller to be a company admin (otherwise 403 forbidden).
        Endpoint: ``GET /v3/users`` (token cost: 1).
        """
        result = self._doer.do("GET", "/v3/users", out_type=UserListItem)
        return result if isinstance(result, list) else []

    def get(self, user_id: str) -> User:
        """Return a user's core fields plus their metadata attributes.

        You can always read your own record; reading another user's record
        requires the caller to be a company admin.
        Endpoint: ``GET /v3/users/{user_id}`` (token cost: 1).
        """
        return self._doer.do("GET", f"/v3/users/{user_id}", out_type=User)

    def get_active_state(self, user_id: str) -> UserActiveState | None:
        """Return the user's active state, or ``None`` when none has been recorded.

        **Restricted.** Requires extended API access AND the
        ``enable_api_user_state_calls`` feature flag on the company. Production
        callers without those receive ``ErrorType.EXTENDED_ACCESS_REQUIRED``.
        Endpoint: ``GET /v3/users/{user_id}/active_state`` (token cost: 1).
        """
        result = self._doer.do("GET", f"/v3/users/{user_id}/active_state")
        if result is None:
            return None
        return UserActiveState.model_validate(result)

    def set_active_state(
        self, user_id: str, request: SetUserActiveStateRequest
    ) -> UserActiveState:
        """Set the user's active state.

        The API records ``source`` as ``api`` and ``last_updated`` as the
        current server time.

        **Restricted.** Requires extended API access AND the
        ``enable_api_user_state_calls`` feature flag. Caller must be either the
        target user or a company admin. The target user's client only visually
        applies the update if they have opted in to ``allow_api_active_state``;
        the first API-driven change prompts them.
        Endpoint: ``POST /v3/users/{user_id}/active_state`` (token cost: 10).
        """
        return self._doer.do(
            "POST",
            f"/v3/users/{user_id}/active_state",
            body=request,
            out_type=UserActiveState,
        )
