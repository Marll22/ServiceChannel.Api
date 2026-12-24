from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import Int32, Int64


class Technician(BaseServiceChannelModel):
    """Represents a technician."""

    id: Optional[Int32] = Field(
        None, alias="Id", description="Technician ID (internal SC ID)."
    )
    auth_user_id: Optional[Int64] = Field(
        None,
        alias="AuthUserId",
        description="Authentication User ID for the technician.",
    )
    certificate_id: Optional[str] = Field(
        None, alias="CertificateId", description="Certificate ID string."
    )
    numeric_certificate_id: Optional[Int32] = Field(
        None, alias="NumericCertificateId", description="Numeric certificate ID."
    )
