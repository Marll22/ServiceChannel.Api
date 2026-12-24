# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Common Development Commands

```bash
# Install dependencies
uv sync

# Install with test dependencies  
uv pip install -e ".[test]"

# Run all tests
pytest

# Run specific test file
pytest tests/test_workorders.py

# Run specific test
pytest tests/test_workorders.py::test_search_work_orders

# Build package
uv build
```

## Architecture Overview

This is an async Python client library for the ServiceChannel v3 API. Key architectural decisions:

1. **Async-first design**: All API operations use `async/await` with httpx as the HTTP client
2. **OAuth2 authentication**: Implemented as a custom httpx Auth class (`ServiceChannelAuth`) that automatically handles token acquisition and refresh
3. **Strong typing**: Pydantic models define all API request/response structures with validation
4. **Pagination handling**: Built-in support for both regular pagination and OData pagination patterns
5. **Retry mechanism**: Exponential backoff with jitter for transient failures (429, 5xx errors)

## Key Implementation Patterns

### API Client Structure
- `ServiceChannel` class in `client.py` is the main entry point
- Methods are organized by resource type (work_orders, users, invoices, etc.)
- Each method handles its own endpoint construction and parameter validation

### Model Organization
- All models inherit from `BaseServiceChannelModel` which configures:
  - `populate_by_name=True` for flexible field naming
  - `use_enum_values=True` for enum serialization
  - `str_strip_whitespace=True` to clean input strings
  - `validate_assignment=True` for runtime validation
  - `extra="ignore"` to handle unknown fields gracefully
- `populate_by_name=True` allows creating objects using either:
  - Python field names (snake_case): `Label(id=123, text="test")`
  - API alias names (PascalCase): `Label(Id=123, Text="test")`
- Models use field aliases to map between Python snake_case and API PascalCase
- DateTime fields are configured with UTC timezone awareness
- Extra fields from API responses are ignored, making the client resilient to API changes

### Status Management
Work order status is complex with two components:
- `primary_status`: Main status (OPEN, COMPLETED, etc.)
- `extended_status`: Sub-status providing more detail
- Combined as `Status` model with specific validation rules

### OData Support
Work order search uses OData endpoints with:
- `$filter` parameter construction
- `$expand` for related entities
- Special pagination handling via `@odata.nextLink`

### Testing Approach
- Integration tests use real sandbox API credentials
- Test fixtures provide pre-configured provider/subscriber clients
- Tests focus on real API interactions rather than mocking