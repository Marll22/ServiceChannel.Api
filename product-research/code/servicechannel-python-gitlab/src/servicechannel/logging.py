"""Logging configuration for ServiceChannel client.

This module provides utilities to configure logging for the ServiceChannel client,
including both business logic and transport-level logging.
"""

import json
import logging
import logging.config
from typing import Any, Dict, Optional, Union


class JSONFormatter(logging.Formatter):
    """Custom JSON formatter that includes extra fields."""
    
    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON including extra fields."""
        # Standard fields
        log_data = {
            "time": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        
        # Add extra fields
        # Skip internal fields
        skip_fields = {
            'name', 'msg', 'args', 'created', 'filename', 'funcName',
            'levelname', 'levelno', 'lineno', 'module', 'msecs',
            'pathname', 'process', 'processName', 'relativeCreated',
            'thread', 'threadName', 'exc_info', 'exc_text', 'stack_info',
            'getMessage', 'message'
        }
        
        for key, value in record.__dict__.items():
            if key not in skip_fields:
                log_data[key] = value
        
        # Add exception info if present
        if record.exc_info:
            log_data['exc_info'] = self.formatException(record.exc_info)
        
        return json.dumps(log_data, default=str)


def configure_logging(
    level: Union[str, int] = logging.INFO,
    format: Optional[str] = None,
    json_format: bool = False,
    log_transport: bool = True,
    transport_level: Union[str, int] = logging.WARNING,
) -> Dict[str, logging.Logger]:
    """
    Configure logging for ServiceChannel client.
    
    This sets up logging for different components:
    - servicechannel.client: Business logic operations
    - servicechannel.auth: Authentication flows
    - httpx: HTTP transport layer
    - httpcore: Low-level HTTP operations
    
    Args:
        level: Logging level for ServiceChannel client operations
        format: Custom log format string (uses default if None)
        json_format: Whether to use JSON formatting
        log_transport: Whether to enable httpx/httpcore logging
        transport_level: Logging level for transport layers
        
    Returns:
        Dict of configured loggers
        
    Example:
        >>> # Basic setup with INFO level
        >>> configure_logging()
        
        >>> # Debug everything including HTTP traffic
        >>> configure_logging(level=logging.DEBUG, transport_level=logging.DEBUG)
        
        >>> # Only log warnings and errors, disable transport logs
        >>> configure_logging(level=logging.WARNING, log_transport=False)
        
        >>> # JSON format for log aggregation
        >>> configure_logging(json_format=True)
    """
    # Default formats
    if format is None and not json_format:
        format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Configure formatters
    if json_format:
        formatters = {
            'default': {
                '()': JSONFormatter,
                'datefmt': '%Y-%m-%d %H:%M:%S',
            }
        }
    else:
        formatters = {
            'default': {
                'format': format,
                'datefmt': '%Y-%m-%d %H:%M:%S',
            }
        }
    
    # Configure handlers
    handlers = {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'default',
            'stream': 'ext://sys.stdout',
        }
    }
    
    # Configure loggers
    loggers = {
        'servicechannel': {
            'level': level,
            'handlers': ['console'],
            'propagate': False,
        },
        'servicechannel.client': {
            'level': level,
            'handlers': ['console'],
            'propagate': False,
        },
        'servicechannel.auth': {
            'level': level,
            'handlers': ['console'],
            'propagate': False,
        },
    }
    
    # Add transport loggers if enabled
    if log_transport:
        loggers.update({
            'httpx': {
                'level': transport_level,
                'handlers': ['console'],
                'propagate': False,
            },
            'httpcore': {
                'level': transport_level,
                'handlers': ['console'],
                'propagate': False,
            }
        })
    
    # Apply configuration
    config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': formatters,
        'handlers': handlers,
        'loggers': loggers,
    }
    
    logging.config.dictConfig(config)
    
    # Return logger instances
    return {
        'client': logging.getLogger('servicechannel.client'),
        'auth': logging.getLogger('servicechannel.auth'),
        'httpx': logging.getLogger('httpx') if log_transport else None,
        'httpcore': logging.getLogger('httpcore') if log_transport else None,
    }


def get_logger_stats() -> Dict[str, Dict[str, Union[str, int]]]:
    """
    Get current logging configuration stats.
    
    Returns:
        Dict with logger names and their effective levels
    """
    stats = {}
    
    for logger_name in ['servicechannel', 'servicechannel.client', 'servicechannel.auth', 
                       'httpx', 'httpcore']:
        logger = logging.getLogger(logger_name)
        stats[logger_name] = {
            'level': logging.getLevelName(logger.getEffectiveLevel()),
            'level_int': logger.getEffectiveLevel(),
            'handlers': len(logger.handlers),
            'propagate': logger.propagate,
        }
    
    return stats