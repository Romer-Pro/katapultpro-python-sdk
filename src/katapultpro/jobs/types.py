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
    """Katapult Pro job."""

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
