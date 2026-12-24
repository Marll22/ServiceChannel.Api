"""Base model for all ServiceChannel models."""

from pydantic import BaseModel, ConfigDict


class BaseServiceChannelModel(BaseModel):
    """Base model with common configuration for all ServiceChannel models."""
    
    model_config = ConfigDict(
        populate_by_name=True,  # Allow field population by both field name and alias
        use_enum_values=True,   # Use enum values instead of enum instances
        str_strip_whitespace=True,  # Strip whitespace from string fields
        validate_assignment=True,   # Validate on assignment
        extra="ignore",  # Ignore extra fields from API responses
    )