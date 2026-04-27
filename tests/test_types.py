"""Tests for SDK types."""


from katapultpro import (
    Connection,
    CreateConnectionRequest,
    CreateJobRequest,
    CreateNodeRequest,
    CreateSectionRequest,
    CreateTraceRequest,
    Job,
    JobPath,
    JobStatus,
    Node,
    Section,
    Trace,
)


class TestJobTypes:
    """Tests for job-related types."""

    def test_job_status_enum(self) -> None:
        """Test JobStatus enum values."""
        assert JobStatus.ACTIVE == "active"
        assert JobStatus.ARCHIVED == "archived"

    def test_job_path_enum(self) -> None:
        """Test JobPath enum values."""
        assert JobPath.NAME == "name"
        assert JobPath.STATUS == "status"
        assert JobPath.METADATA == "metadata"

    def test_create_job_request(self) -> None:
        """Test CreateJobRequest model."""
        request = CreateJobRequest(name="Test Job", model="pole")
        assert request.name == "Test Job"
        assert request.model == "pole"
        assert request.metadata is None

    def test_create_job_request_with_metadata(self) -> None:
        """Test CreateJobRequest with metadata."""
        request = CreateJobRequest(
            name="Test Job",
            model="pole",
            metadata={"key": "value"},
        )
        assert request.metadata == {"key": "value"}

    def test_job_model(self) -> None:
        """Test Job model parsing."""
        job = Job.model_validate({
            "id": "job-123",
            "name": "Test Job",
            "status": "active",
        })
        assert job.id == "job-123"
        assert job.name == "Test Job"
        assert job.status == JobStatus.ACTIVE


class TestNodeTypes:
    """Tests for node-related types."""

    def test_create_node_request(self) -> None:
        """Test CreateNodeRequest model."""
        request = CreateNodeRequest(latitude=40.0, longitude=-80.0)
        assert request.latitude == 40.0
        assert request.longitude == -80.0

    def test_node_model(self) -> None:
        """Test Node model parsing."""
        node = Node.model_validate({
            "id": "node-123",
            "latitude": 40.0,
            "longitude": -80.0,
            "button": "P1",
        })
        assert node.id == "node-123"
        assert node.latitude == 40.0
        assert node.button == "P1"


class TestConnectionTypes:
    """Tests for connection-related types."""

    def test_create_connection_request(self) -> None:
        """Test CreateConnectionRequest model."""
        request = CreateConnectionRequest(
            node_id_1="node-1",
            node_id_2="node-2",
        )
        assert request.node_id_1 == "node-1"
        assert request.node_id_2 == "node-2"

    def test_connection_model(self) -> None:
        """Test Connection model parsing."""
        conn = Connection.model_validate({
            "id": "conn-123",
            "node_id_1": "node-1",
            "node_id_2": "node-2",
        })
        assert conn.id == "conn-123"
        assert conn.node_id_1 == "node-1"


class TestSectionTypes:
    """Tests for section-related types."""

    def test_create_section_request(self) -> None:
        """Test CreateSectionRequest model."""
        request = CreateSectionRequest(
            make_midpoint=True,
            latitude=40.0,
            longitude=-80.0,
        )
        assert request.make_midpoint is True
        assert request.latitude == 40.0

    def test_section_model(self) -> None:
        """Test Section model parsing."""
        section = Section.model_validate({
            "id": "section-123",
            "key": "midspan",
            "latitude": 40.0,
        })
        assert section.id == "section-123"
        assert section.key == "midspan"


class TestTraceTypes:
    """Tests for trace-related types."""

    def test_create_trace_request(self) -> None:
        """Test CreateTraceRequest model."""
        request = CreateTraceRequest(
            trace_type="cable",
            attributes={"company": "Acme"},
        )
        assert request.trace_type == "cable"
        assert request.attributes == {"company": "Acme"}

    def test_trace_model(self) -> None:
        """Test Trace model parsing."""
        trace = Trace.model_validate({
            "id": "trace-123",
            "trace_type": "cable",
            "company": "Acme",
        })
        assert trace.id == "trace-123"
        assert trace.trace_type == "cable"
        assert trace.company == "Acme"
