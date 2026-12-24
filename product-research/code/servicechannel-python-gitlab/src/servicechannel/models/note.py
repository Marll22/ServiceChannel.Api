from __future__ import annotations

from typing import List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .action import ActionResolveDetails
from .common import CountDescriptor
from .types import DateTime, Int32, Int64, NoteType


class Note(BaseServiceChannelModel):
    """Represents a note associated with an entity (e.g., WorkOrder)."""

    id: Optional[Int64] = Field(None, alias="Id", description="Note ID.")
    note_type: Optional[NoteType] = Field(
        None, alias="NoteType", description="Type of note (SystemNote or UsersNote)."
    )
    number: Optional[Int32] = Field(
        None, alias="Number", description="Sequential number of the note within the WO."
    )
    note_data: Optional[str] = Field(
        None, alias="NoteData", description="The content/text of the note."
    )
    date_created: Optional[DateTime] = Field(
        None, alias="DateCreated", description="Timestamp when the note was created."
    )
    scheduled_date: Optional[DateTime] = Field(
        None,
        alias="ScheduledDate",
        description="Scheduled date associated with the note, if any.",
    )
    follow_up_date: Optional[DateTime] = Field(
        None, alias="FollowUpDate", description="Follow-up date for the note, if any."
    )
    action_required: bool = Field(
        False,
        alias="ActionRequired",
        description="Indicates if action is required for this note.",
    )
    mailed_to: Optional[str] = Field(
        None, alias="MailedTo", description="Email addresses the note was mailed to."
    )
    created_by: Optional[str] = Field(
        None,
        alias="CreatedBy",
        description="Username or identifier of the note creator.",
    )
    # created_by_user: Optional[User] = Field(None, alias='CreatedByUser', description="User object of the creator.") # Forward reference - kept commented
    visibility: Optional[Int32] = Field(
        None,
        alias="Visibility",
        description="Visibility level (0: Public, 1: Provider Only, 2: Client Only, 3: Subscriber Only).",
    )
    date_created_dto: Optional[DateTime] = Field(
        None, alias="DateCreated_DTO", description="Date created with timezone offset."
    )  # Note: API uses underscore
    action_resolve_details: Optional[ActionResolveDetails] = Field(
        None,
        alias="ActionResolveDetails",
        description="Details if the note action has been resolved.",
    )
    document_id: Optional[str] = Field(
        None, alias="DocumentId", description="Document ID associated with the note."
    )
    attachment_ids: Optional[List[Int32]] = Field(
        None,
        alias="AttachmentIds",
        description="List of attachment IDs linked to this note.",
    )


class NoteInfo(BaseServiceChannelModel):
    """Basic information about a note, often used in descriptors."""

    id: Optional[Int64] = Field(None, alias="Id")
    document_id: Optional[str] = Field(None, alias="DocumentId")
    number: Optional[Int32] = Field(None, alias="Number")
    note_data: Optional[str] = Field(None, alias="NoteData")
    date_created: Optional[DateTime] = Field(None, alias="DateCreated")
    action_required: bool = Field(False, alias="ActionRequired")
    mailed_to: Optional[str] = Field(None, alias="MailedTo")
    created_by: Optional[str] = Field(None, alias="CreatedBy")

    @property
    def pretty_print(self) -> str:
        """Returns a formatted string representation of the note."""
        return f"Note #{self.date_created.strftime('%Y-%m-%d %H:%M:%S')} {self.created_by}:\n{self.note_data}"


class NotesDescriptor(BaseServiceChannelModel):
    """Descriptor for note information (counts, last note)."""

    work_order_id: Optional[Int32] = Field(None, alias="WorkOrderId")
    last: Optional[NoteInfo] = Field(None, alias="Last")
    count: Optional[CountDescriptor] = Field(
        None, alias="Count"
    )  # Assumes CountDescriptor is defined


class GetNotesResponse(BaseServiceChannelModel):
    """Response model for retrieving notes."""
    notes: List[Note] = Field(default_factory=list, alias="Notes")
    all_notes_count: Optional[Int32] = Field(
        None, alias="AllNotesCount", description="Total number of all notes."
    )
    user_notes_count: Optional[Int32] = Field(
        None, alias="UserNotesCount", description="Total number of user notes."
    )
    system_notes_count: Optional[Int32] = Field(
        None, alias="SystemNotesCount", description="Total number of system notes."
    )


class CreateNoteAction(BaseServiceChannelModel):
    """Request model for creating a new note."""

    note: str = Field(..., alias="Note", description="Text of the note.")
    mailed_to: Optional[str] = Field(
        None, alias="MailedTo", description="Email address(es) for notification."
    )
    action_required: bool = Field(
        False,
        alias="ActionRequired",
        description="Indicates if action is required for this note.",
    )
    scheduled_date: Optional[DateTime] = Field(
        None,
        alias="ScheduledDate",
        description="Scheduled date associated with the note, if any.",
    )
    follow_up_date: Optional[DateTime] = Field(
        None,
        alias="FollowUpDate",
        description="Follow-up date for the note, if any.",
    )
    visibility: Optional[Int32] = Field(
        None,
        alias="Visibility",
        description="Visibility level (0: Public, 1: Provider Only, 2: Client Only, 3: Subscriber Only).",
    )
    actor: Optional[str] = Field(
        None, alias="Actor", description="Name of the actor performing the action."
    )
    notify_followers: bool = Field(
        False,
        alias="NotifyFollowers",
        description="If true, email alert will be sent to WO followers.",
    )
    do_not_send_email: bool = Field(
        False,
        alias="DoNotSendEmail",
        description="If true, no email alert will be sent.",
    )

    @classmethod
    def create(cls, note_text: str, notify_followers: bool = False):
        """Creates a new note request with the specified text and notification option."""
        return cls(
            note=note_text,
            notify_followers=notify_followers,
        )
