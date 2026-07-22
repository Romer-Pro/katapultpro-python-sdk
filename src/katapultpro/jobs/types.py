"""Types for the Jobs API."""

from enum import StrEnum
from typing import Any

from pydantic import BaseModel


class JobStatus(StrEnum):
    """Job status values."""

    ACTIVE = "active"
    ARCHIVED = "archived"


class JobPath(StrEnum):
    """Available paths for partial job retrieval."""

    NAME = "name"
    JOB_CREATOR = "job_creator"
    JOB_OWNER = "job_owner"
    PROJECT_FOLDER = "project_folder"
    PROJECT_ID = "project_id"
    STATUS = "status"
    DONE = "done"
    MAP_STYLES = "map_styles"
    METADATA = "metadata"
    SHARING = "sharing"


class Job(BaseModel):
    """Katapult Pro job.

    ``last_updated`` is present on list entries and, when available, on
    individual job responses — it is the ordering key used by the
    :attr:`ListJobsOptions.last_updated` filter and is returned as an
    ISO-8601 date/time string.
    """

    id: str
    name: str | None = None
    model: str | None = None
    status: JobStatus | None = None
    map_styles: str | None = None
    job_creator: str | None = None
    job_owner: str | None = None
    project_folder: str | None = None
    project_id: str | None = None
    metadata: dict[str, Any] | None = None
    sharing: dict[str, Any] | None = None
    done: bool | None = None
    last_updated: str | None = None


class CreateJobRequest(BaseModel):
    """Request to create a new job."""

    name: str
    model: str
    map_styles: str | None = None
    metadata: dict[str, Any] | None = None
    sharing: dict[str, Any] | None = None


class UpdateJobRequest(BaseModel):
    """Request to update an existing job."""

    name: str | None = None
    model: str | None = None
    map_styles: str | None = None
    metadata: dict[str, Any] | None = None
    sharing: dict[str, Any] | None = None


class GetJobOptions(BaseModel):
    """Options for retrieving a job."""

    paths: list[JobPath] | None = None


class ListJobsOptions(BaseModel):
    """Optional query parameters for :meth:`JobsClient.list`.

    Results are ordered by ``last_updated`` descending. Use ``last_updated``
    to fetch only jobs changed after a given time, and ``limit`` to cap the
    result count. ``metadata_filter`` is ignored when ``list`` is True.
    """

    # If True, archived jobs are included. Default: only active jobs.
    include_archived: bool = False
    # ``attribute:value`` filter; comma-separate multiple
    # (e.g. ``"city:Buffalo,status:done"``). Ignored when ``list`` is True.
    metadata_filter: str | None = None
    # If True, returns lightweight list entries instead of the default
    # permission entries. When set, ``metadata_filter`` is ignored.
    list: bool = False
    # ISO-8601 date/time; return only jobs updated strictly after this time.
    last_updated: str | None = None
    # Maximum number of records to return (positive integer, no upper cap).
    limit: int | None = None


class RawJobWritePayload(BaseModel):
    """Marker type — restricted raw job writes accept an arbitrary dict.

    See :meth:`JobsClient.raw_write` for details.
    """

    model_config = {"extra": "allow"}
