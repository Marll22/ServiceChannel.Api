from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import DateTime, Int32, Int64


class Attachment(BaseServiceChannelModel):
    """Represents a file attachment."""

    id: Optional[Int32] = Field(None, alias="Id", description="Attachment ID.")
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the attachment."
    )
    name: Optional[str] = Field(
        None, alias="Name", description="Filename of the attachment."
    )
    time_stamp: Optional[DateTime] = Field(
        None,
        alias="TimeStamp",
        description="Timestamp of the attachment creation/modification.",
    )
    uri: Optional[str] = Field(
        None, alias="Uri", description="URI/Path to the attachment."
    )
    note_id: Optional[Int64] = Field(
        None,
        alias="NoteId",
        description="Note ID if attached to a note, null otherwise.",
    )
    visibility: Optional[Int32] = Field(
        None,
        alias="Visibility",
        description="Visibility level (e.g., 0: Public, 1: Provider Only, 2: Client Only).",
    )
    is_invoice_digital_copy: bool = Field(
        False,
        alias="IsInvoiceDigitalCopy",
        description="Indicates if this is a digital copy of an invoice.",
    )


class AttachmentsDescriptor(BaseServiceChannelModel):
    """Descriptor for attachment information (counts)."""

    # count: Optional[CountDescriptor] = Field(None, alias='Count') # Definition of CountDescriptor assumed/needed
    pass  # Add 'count' field if CountDescriptor definition is available
