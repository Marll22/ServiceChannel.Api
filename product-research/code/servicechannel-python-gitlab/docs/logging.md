# ServiceChannel Client Logging

The ServiceChannel client provides comprehensive logging to help with debugging, monitoring, and troubleshooting.

## Quick Start

```python
import logging
from servicechannel import configure_logging

# Basic setup - INFO level for business operations
configure_logging()

# Debug everything including HTTP traffic
configure_logging(level=logging.DEBUG, transport_level=logging.DEBUG)

# Production setup - only warnings and errors
configure_logging(level=logging.WARNING, log_transport=False)
```

## Logger Hierarchy

The client uses several loggers for different components:

- **`servicechannel.client`** - Business operations (finding work orders, creating notes, etc.)
- **`servicechannel.auth`** - OAuth2 authentication flows
- **`servicechannel.auth.flow`** - Detailed token management
- **`httpx`** - HTTP client operations (requests/responses)
- **`httpcore`** - Low-level HTTP transport

## Configuration Options

### Basic Configuration

```python
from servicechannel import configure_logging

# Configure with different levels
configure_logging(
    level=logging.INFO,           # ServiceChannel operations
    transport_level=logging.WARNING,  # HTTP transport
    log_transport=True,           # Enable/disable transport logs
)
```

### JSON Format

For log aggregation systems:

```python
configure_logging(json_format=True)
```

### Custom Format

```python
custom_format = "%(asctime)s | %(name)-30s | %(levelname)-8s | %(message)s"
configure_logging(format=custom_format)
```

## What Gets Logged

### Business Operations

All high-level operations are logged with context:

```
2024-01-15 10:30:45 - servicechannel.client - INFO - Finding work order
2024-01-15 10:30:46 - servicechannel.client - INFO - Work order found
```

With debug level, you'll see additional details:

```json
{
  "client_id": "abc123",
  "work_order_id": 12345,
  "status": "OPEN"
}
```

### Authentication

Auth flows are logged to help diagnose token issues:

```
2024-01-15 10:30:00 - servicechannel.auth - INFO - Acquiring new token with password grant for user: john.doe
2024-01-15 10:30:01 - servicechannel.auth.flow - INFO - Token obtained successfully
2024-01-15 10:30:01 - servicechannel.auth - DEBUG - Token will expire at Mon Jan 15 11:30:01 2024 (with 60s buffer)
```

### HTTP Transport

When enabled, httpx logs show full request/response details:

```
2024-01-15 10:30:45 - httpx - DEBUG - HTTP Request: POST https://api.servicechannel.com/v3/workorders/12345/notes
2024-01-15 10:30:46 - httpx - DEBUG - HTTP Response: 200 OK
```

### Errors and Retries

Failures include full context for troubleshooting:

```
2024-01-15 10:30:45 - servicechannel.client - WARNING - Request failed
{
  "client_id": "abc123",
  "method": "GET",
  "url": "https://api.servicechannel.com/v3/workorders/12345",
  "status_code": 429,
  "attempt": 1,
  "max_attempts": 3
}
2024-01-15 10:30:45 - servicechannel.client - WARNING - Retrying request
{
  "delay_seconds": 2.5,
  "attempt": 2,
  "reason": "Rate limit exceeded"
}
```

## Production Best Practices

### 1. Appropriate Log Levels

```python
# Development
configure_logging(level=logging.DEBUG, transport_level=logging.DEBUG)

# Staging
configure_logging(level=logging.INFO, transport_level=logging.WARNING)

# Production
configure_logging(level=logging.WARNING, log_transport=False)
```

### 2. Structured Logging

Use JSON format for centralized logging:

```python
configure_logging(
    json_format=True,
    level=logging.INFO,
)
```

### 3. Separate Components

Configure different levels for different needs:

```python
import logging

# Configure base
configure_logging()

# Detailed auth debugging
logging.getLogger("servicechannel.auth").setLevel(logging.DEBUG)

# Suppress noisy transport logs
logging.getLogger("httpcore").setLevel(logging.ERROR)
```

### 4. Log Rotation

Use Python's RotatingFileHandler:

```python
import logging.handlers

# Get the ServiceChannel logger
logger = logging.getLogger("servicechannel")

# Add rotating file handler
handler = logging.handlers.RotatingFileHandler(
    "servicechannel.log",
    maxBytes=10*1024*1024,  # 10MB
    backupCount=5
)
handler.setFormatter(logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
))
logger.addHandler(handler)
```

## Debugging Common Issues

### Authentication Problems

Enable auth logging:

```python
logging.getLogger("servicechannel.auth").setLevel(logging.DEBUG)
logging.getLogger("servicechannel.auth.flow").setLevel(logging.DEBUG)
```

### HTTP Issues

Enable transport logging:

```python
logging.getLogger("httpx").setLevel(logging.DEBUG)
```

### Performance Issues

Look for retry patterns:

```python
# Configure to see all retries
configure_logging(level=logging.INFO)
```

## Example: Full Diagnostic Logging

When working with ServiceChannel support:

```python
import logging
from servicechannel import configure_logging

# Enable everything
configure_logging(
    level=logging.DEBUG,
    transport_level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
)

# Run your problematic code
client = ServiceChannel(config)
await client.initialize()
work_order = await client.find_work_order(12345)
```

This will produce detailed logs including:
- All HTTP requests/responses with headers and bodies
- OAuth token exchanges
- Retry attempts with backoff calculations
- Timing information
- Full error stack traces

Share these logs with support for fastest resolution.