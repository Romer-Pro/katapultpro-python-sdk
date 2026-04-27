# katapultpro-python-sdk
An unofficial SDK in Python to interact with Katapult Pro

Python SDK for the Katapult Pro API v3.

## Installation

```bash
pip install katapultpro
```

Or with uv:

```bash
uv add katapultpro
```

## Quick Start

```python
from katapultpro import Client

# Create client
client = Client(api_key="your-api-key")

# List all jobs
jobs = client.list_jobs()

# Use scoped access (recommended)
scope = client.job("job-123")
nodes = scope.nodes().list()
connections = scope.connections().list()
photos = scope.photos().list()
traces = scope.traces().list()
```

## Features

- **Full API parity** with the Go SDK
- **Type-safe** with Pydantic models and full type hints
- **Scoped access pattern** for clean, fluent API usage
- **Rate limiting** support to avoid API throttling
- **Context manager** support for proper resource cleanup

## Usage Patterns

### Scoped Access (Recommended)

```python
# Work within a job scope
scope = client.job("job-123")

# Access resources without repeating job ID
nodes = scope.nodes().list()
connections = scope.connections().list()
photos = scope.photos().list()
traces = scope.traces().list()

# Nested scoping for sections
section = (
    scope
    .connections()
    .connection("conn-456")
    .sections()
    .section("section-789")
    .get()
)

# Photo elements and anchors
photo_scope = scope.photos().photo("photo-id")
elements = photo_scope.elements().list()
anchors = photo_scope.anchors().list()
```

### Direct Access

```python
# Direct methods on client
jobs = client.list_jobs()
job = client.get_job("job-123")
job = client.create_job(CreateJobRequest(name="My Job", model="pole"))
```

### Rate Limiting

```python
from katapultpro import Client, DEFAULT_RATE_LIMIT_INTERVAL

# Enable rate limiting (1 request per 50ms)
client = Client(
    api_key="your-api-key",
    rate_limit_interval=DEFAULT_RATE_LIMIT_INTERVAL,
)
```

### Token Bucket Tracking

```python
# Access token count after requests
client.list_jobs()
if client.last_meta:
    print(f"Tokens: {client.last_meta.token_count}")
    print(f"Last refill: {client.last_meta.last_refill_time}")
```

### Error Handling

```python
from katapultpro import APIError

try:
    job = client.get_job("invalid-id")
except APIError as e:
    print(f"API error {e.status_code} ({e.error_type}): {e.message}")
```

### Context Manager

```python
with Client(api_key="your-api-key") as client:
    jobs = client.list_jobs()
# Client is automatically closed
```

## API Reference

### Jobs

- `client.list_jobs()` - List all jobs
- `client.get_job(job_id, options?)` - Get a job
- `client.create_job(request)` - Create a job
- `client.update_job(job_id, request)` - Update a job
- `client.get_job_status(job_id)` - Get job status
- `client.update_job_status(job_id, status)` - Update job status

### Nodes (via job scope)

- `scope.nodes().list()` - List all nodes
- `scope.nodes().get(node_id)` - Get a node
- `scope.nodes().create(request)` - Create a node
- `scope.nodes().update(node_id, request, options?)` - Update a node
- `scope.nodes().upload_photo(node_id, image_data, options?)` - Upload photo
- `scope.nodes().delete(node_id)` - Delete a node

### Connections (via job scope)

- `scope.connections().list()` - List all connections
- `scope.connections().get(connection_id)` - Get a connection
- `scope.connections().create(request)` - Create a connection
- `scope.connections().update(connection_id, request, options?)` - Update
- `scope.connections().delete(connection_id)` - Delete a connection

### Sections (via connection scope)

- `conn_scope.sections().list()` - List all sections
- `conn_scope.sections().get(section_key)` - Get a section
- `conn_scope.sections().create(request)` - Create a section
- `conn_scope.sections().update(section_key, request, options?)` - Update
- `conn_scope.sections().upload_photo(section_key, image_data, options?)` - Upload
- `conn_scope.sections().delete(section_key)` - Delete a section

### Photos (via job scope)

- `scope.photos().list()` - List all photos
- `scope.photos().get(photo_id)` - Get a photo
- `scope.photos().upload(image_data)` - Upload a photo
- `scope.photos().associate(photo_id, request)` - Associate photo

### Photo Elements (via photo scope)

- `photo_scope.elements().list()` - List elements
- `photo_scope.elements().get(element_id)` - Get an element
- `photo_scope.elements().create(request)` - Create an element
- `photo_scope.elements().update(element_id, request, options?)` - Update
- `photo_scope.elements().delete(element_id)` - Delete an element

### Photo Anchors (via photo scope)

- `photo_scope.anchors().list()` - List anchors
- `photo_scope.anchors().get(anchor_id)` - Get an anchor
- `photo_scope.anchors().create(request)` - Create an anchor
- `photo_scope.anchors().update(anchor_id, request, options?)` - Update
- `photo_scope.anchors().delete(anchor_id)` - Delete an anchor

### Traces (via job scope)

- `scope.traces().list()` - List all traces
- `scope.traces().get(trace_id)` - Get a trace
- `scope.traces().create(request)` - Create a trace
- `scope.traces().update(trace_id, request, options?)` - Update a trace
- `scope.traces().delete(trace_id)` - Delete a trace

## License

MIT
