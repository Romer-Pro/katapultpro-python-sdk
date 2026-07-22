"""Tests for the v3-alignment updates: new envelope handling, new endpoints,
new list-filter query params, new domain packages, restricted raw-write.

These tests use a stub httpx transport so they run without the real API.
"""

from typing import Any

import httpx
import pytest

from katapultpro import (
    APIError,
    AuthErrorType,
    Client,
    ErrorType,
    GetModelOptions,
    GetPhotoURLOptions,
    ListJobsOptions,
    ListNodesOptions,
    ListTrackedActionsOptions,
    SetUserActiveStateRequest,
    UserActiveStatePage,
    UserActiveStateSource,
)


def _client_with_handler(handler: httpx.MockTransport) -> Client:
    """Build a Client wired to an httpx MockTransport."""
    return Client("key", http_client=httpx.Client(transport=handler))


# ---------------------------------------------------------------------------
# Envelope handling
# ---------------------------------------------------------------------------


class TestEnvelope:
    """Auth-error envelope handling + standard error envelope classification."""

    def test_standard_error_envelope(self) -> None:
        """{status:'error', message, type, meta} → APIError with populated fields."""

        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(
                404,
                json={
                    "status": "error",
                    "message": "job not found",
                    "type": "not_found",
                    "meta": {"token_count": 9998, "last_refill_time": 123},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        with pytest.raises(APIError) as exc_info:
            client.get_job("missing")
        err = exc_info.value
        assert err.status_code == 404
        assert err.error_type == ErrorType.NOT_FOUND.value
        assert err.is_auth_error() is False
        assert err.meta is not None
        assert err.meta.token_count == 9998
        client.close()

    def test_auth_error_envelope(self) -> None:
        """{error:'INVALID API KEY'} (no meta) → APIError with is_auth_error() True."""

        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(401, json={"error": "INVALID API KEY"})

        client = _client_with_handler(httpx.MockTransport(handler))
        with pytest.raises(APIError) as exc_info:
            client.list_jobs()
        err = exc_info.value
        assert err.is_auth_error() is True
        assert err.status_code == 401
        assert err.message == AuthErrorType.INVALID_API_KEY.value
        assert err.meta is None
        client.close()


# ---------------------------------------------------------------------------
# List filters
# ---------------------------------------------------------------------------


class TestListFilters:
    """New list/last_updated/limit params on ListJobs and ListNodes."""

    def test_list_jobs_options(self) -> None:
        seen: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": [],
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.list_jobs(
            ListJobsOptions(
                include_archived=True,
                metadata_filter="city:Buffalo",
                list=True,
                last_updated="2026-06-01T00:00:00Z",
                limit=500,
            )
        )
        assert seen["includeArchived"] == "true"
        assert seen["metadataFilter"] == "city:Buffalo"
        assert seen["list"] == "true"
        assert seen["last_updated"] == "2026-06-01T00:00:00Z"
        assert seen["limit"] == "500"
        client.close()

    def test_list_nodes_options(self) -> None:
        seen: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": [],
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.job("j1").nodes().list(
            ListNodesOptions(last_updated="2026-06-01T00:00:00Z", limit=50)
        )
        assert seen["last_updated"] == "2026-06-01T00:00:00Z"
        assert seen["limit"] == "50"
        client.close()


# ---------------------------------------------------------------------------
# Photo download URL
# ---------------------------------------------------------------------------


class TestGetPhotoURL:
    def test_default(self) -> None:
        seen: dict[str, Any] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen["path"] = request.url.path
            seen["params"] = dict(request.url.params)
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {"url": "https://cdn/x.webp"},
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        url = client.job("j1").photos().photo("p1").get_url()
        assert seen["path"] == "/api/v3/jobs/j1/photos/p1/url"
        assert "file_size" not in seen["params"]
        assert "file_type" not in seen["params"]
        assert url == "https://cdn/x.webp"
        client.close()

    def test_with_options(self) -> None:
        seen: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {"url": "https://cdn/thumb.jpeg"},
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        url = (
            client.job("j1")
            .photos()
            .photo("p1")
            .get_url(GetPhotoURLOptions(file_size="tiny", file_type="jpeg"))
        )
        assert seen["file_size"] == "tiny"
        assert seen["file_type"] == "jpeg"
        assert url == "https://cdn/thumb.jpeg"
        client.close()


# ---------------------------------------------------------------------------
# Restricted raw job write
# ---------------------------------------------------------------------------


class TestRawJobWrite:
    def test_raw_write_target(self) -> None:
        seen: dict[str, Any] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen["method"] = request.method
            seen["path"] = request.url.path
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": None,
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.raw_write_job("j1", {"nodes/n1/attributes/note/i1": "set via raw"})
        assert seen["method"] == "POST"
        assert seen["path"] == "/api/v3/jobs/j1/raw"
        client.close()


# ---------------------------------------------------------------------------
# Models / users / companies
# ---------------------------------------------------------------------------


class TestModels:
    def test_list_and_get(self) -> None:
        seen: list[tuple[str, dict[str, str]]] = []

        def handler(request: httpx.Request) -> httpx.Response:
            seen.append((request.url.path, dict(request.url.params)))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {"available": ["m1"]},
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.list_models()
        client.get_model(
            "my-model", GetModelOptions(paths=["attribute_types", "node_types"])
        )
        assert seen[0][0] == "/api/v3/models"
        assert seen[1][0] == "/api/v3/models/my-model"
        assert seen[1][1]["paths"] == "attribute_types,node_types"
        client.close()


class TestUsers:
    def test_list_and_get_active_state_null(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            if request.url.path == "/api/v3/users":
                return httpx.Response(
                    200,
                    json={
                        "status": "success",
                        "data": [{"uid": "u1", "email": "a@b.com"}],
                        "meta": {"token_count": 9999, "last_refill_time": 0},
                    },
                )
            # active_state null
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": None,
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        users = client.list_users()
        assert len(users) == 1 and users[0].uid == "u1"
        assert client.get_user_active_state("u1") is None
        client.close()

    def test_set_active_state(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {
                        "source": "api",
                        "page": "map",
                        "path": "jobs/j1",
                        "last_updated": 123,
                    },
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        state = client.set_user_active_state(
            "u1",
            SetUserActiveStateRequest(path="jobs/j1", page=UserActiveStatePage.MAP),
        )
        assert state.source == UserActiveStateSource.API
        assert state.page == UserActiveStatePage.MAP
        client.close()


class TestCompanies:
    def test_tracked_actions_with_filters(self) -> None:
        seen: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": [
                        {"id": "r1", "job_id": "j1", "source": "desktop"}
                    ],
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        rows = client.company("comp-1").list_tracked_actions(
            ListTrackedActionsOptions(
                uid="u1", job_id="j1", action_id="a1", limit=50
            )
        )
        assert seen["uid"] == "u1"
        assert seen["job_id"] == "j1"
        assert seen["action_id"] == "a1"
        assert seen["limit"] == "50"
        assert len(rows) == 1 and rows[0].id == "r1"
        client.close()

    def test_action_models(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            assert request.url.path == "/api/v3/companies/comp-1/action_models"
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": [
                        {
                            "id": "g1",
                            "name": "General",
                            "actions": [
                                {"action_id": "a1", "action_name": "Reviewed"}
                            ],
                        }
                    ],
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        groups = client.company("comp-1").list_action_models()
        assert len(groups) == 1 and groups[0].actions is not None
        assert groups[0].actions[0].action_name == "Reviewed"
        client.close()


# ---------------------------------------------------------------------------
# Runtime-fix regression tests (guard against a re-regression)
# ---------------------------------------------------------------------------


class TestMethodAndPathFixes:
    """Regression tests locking in the four runtime bugs fixed in this cycle."""

    def test_update_uses_post_not_put(self) -> None:
        from katapultpro import UpdateNodeRequest

        seen: dict[str, Any] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen["method"] = request.method
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {"id": "n1"},
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.job("j1").nodes().update("n1", UpdateNodeRequest(latitude=1.0))
        assert seen["method"] == "POST"
        client.close()

    def test_photo_elements_and_calibration_anchors_paths(self) -> None:
        paths: list[str] = []

        def handler(request: httpx.Request) -> httpx.Response:
            paths.append(request.url.path)
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": [],
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.job("j1").photos().photo("p1").elements().list()
        client.job("j1").photos().photo("p1").anchors().list()
        assert paths == [
            "/api/v3/jobs/j1/photos/p1/photo_elements",
            "/api/v3/jobs/j1/photos/p1/calibration_anchors",
        ]
        client.close()

    def test_only_if_exists_camel_case_param(self) -> None:
        from katapultpro import UpdateNodeOptions, UpdateNodeRequest

        seen: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            seen.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "status": "success",
                    "data": {"id": "n1"},
                    "meta": {"token_count": 9999, "last_refill_time": 0},
                },
            )

        client = _client_with_handler(httpx.MockTransport(handler))
        client.job("j1").nodes().update(
            "n1",
            UpdateNodeRequest(latitude=1.0),
            UpdateNodeOptions(only_if_exists=True),
        )
        assert seen["onlyIfExists"] == "true"
        assert "only_if_exists" not in seen
        client.close()
