from __future__ import annotations

from typing import Optional

from pydantic import Field

from .base import BaseServiceChannelModel

from .types import (
    DateTime,
    Double,
    ExtendedStatus,
    Int32,
    Int64,
    PrimaryStatus,
    WorkActivityActionStatus,
)


class UniversalCheckInAction(BaseServiceChannelModel):
    """
    Request body model for the POST /workorders/{workorderId}/universalCheckIn endpoint.
    Used to record the start of a technician's activity (travel, repair, custom).
    """

    work_type_id: Int32 = Field(
        1,
        alias="WorkTypeId",
        description="Numeric ID for the type of work (e.g., 1 for Repair, 2 for Travel).",
    )
    user_id: Optional[Int32] = Field(
        None,
        alias="UserId",
        description="Unique numeric identifier of the technician checking in.",
    )
    techs_count: Optional[Int32] = Field(
        default=1,
        alias="TechsCount",
        description="Number of technicians checking in with this action. Defaults to 1.",
    )
    latitude: Optional[Double] = Field(
        None,
        alias="Latitude",
        description="Latitude coordinate of the technician. Required for some check-in types/permissions.",
    )
    longitude: Optional[Double] = Field(
        None,
        alias="Longitude",
        description="Longitude coordinate of the technician. Required for some check-in types/permissions.",
    )
    check_in_time: Optional[DateTime] = Field(
        None,
        alias="CheckInTime",
        description="Specific check-in time (requires XML permission). Defaults to current time if None.",
    )
    actor: Optional[str] = Field(
        None,
        alias="Actor",
        description="Name of the person performing the action via API, if different from the user.",
    )

    @classmethod
    def repair_checkin_user(
        cls,
        user_id: int,
        check_in_time: DateTime,
        techs_count: Optional[int] = 1,
    ):
        """
        Factory method to create a checkin request for a repair activity with a specific user ID.
        """
        return cls(
            work_type_id=1,
            user_id=user_id,
            check_in_time=check_in_time,
        )


class UniversalCheckInOutResponse(BaseServiceChannelModel):
    mechanic_id: Int32 = Field(
        ..., alias="MechanicId", description="ID of the mechanic."
    )


class UniversalCheckOutAction(BaseServiceChannelModel):
    """
    Request body model for the POST /workorders/{workorderId}/universalCheckOut endpoint.
    Used to record the end of a technician's activity and potentially update WO status/resolution.

    WARNING!
    Api docs suggest that primary status should be pascal case:
    Enum:
    [ NoStatusChange, InProgress, Completed, WaitingForQuote, PartsOnOrder, Incomplete ]
    , however their api when listing available statuses
    lists:

    [{'Id': 3, 'Name': 'COMPLETED', 'Extended': ['NO CHARGE'], 'ExtendedStatuses': [{'Id': 11545, 'Name': 'NO CHARGE'}]
    {'Id': 2, 'Name': 'IN PROGRESS', 'Extended': ['DISPATCH CONFIRMED', 'INCOMPLETE', 'PARTS ON ORDER', 'WAITING FOR QUOTE'],
    ...
    Therefore we are using IN PROGRESS, not InProgress.
    I tested this and it accepts both 'In Progress' and IN PROGRESS for the primary,
    however for extended status only PARTS ON ORDER was accepted, whereas PartsOnOrder was not..
    """

    work_type_id: Int32 = Field(
        1,
        alias="WorkTypeId",
        description="Numeric ID for the type of work (should match the corresponding check-in).",
    )
    user_id: Optional[Int32] = Field(
        None,
        alias="UserId",
        description="Unique numeric identifier of the technician checking out (should match the corresponding check-in).",
    )
    primary_status: Optional[PrimaryStatus] = Field(
        PrimaryStatus.NO_STATUS_CHANGE,
        alias="PrimaryStatus",
        description="Primary status to set the work order to upon check-out (e.g., Completed, InProgress).",
    )
    extended_status: Optional[ExtendedStatus] = Field(
        None,
        alias="ExtendedStatus",
        description="Extended status to set the work order to upon check-out.",
    )
    action_status: Optional[WorkActivityActionStatus] = Field(
        default="Complete",
        alias="ActionStatus",
        description="Status of the activity being checked out ('Complete' or 'Cancel'). Defaults to 'Complete'.",
    )
    resolution: Optional[str] = Field(
        None,
        alias="Resolution",
        description="Comment or resolution text provided at check-out.",
    )
    latitude: Optional[Double] = Field(
        None,
        alias="Latitude",
        description="Latitude coordinate of the technician. Required for some check-out types/permissions.",
    )
    longitude: Optional[Double] = Field(
        None,
        alias="Longitude",
        description="Longitude coordinate of the technician. Required for some check-out types/permissions.",
    )
    check_out_time: Optional[DateTime] = Field(
        None,
        alias="CheckOutTime",
        description="Specific check-out time (requires XML permission). Defaults to current time if None.",
    )
    checkout_all: Optional[bool] = Field(
        default=None,
        alias="CheckOutAll",
        description="Flag to indicate if all technicians associated with the UserId should be checked out.",
    )
    actor: Optional[str] = Field(
        None,
        alias="Actor",
        description="Name of the person performing the action via API, if different from the user.",
    )
    signature_attachment_id: Optional[Int32] = Field(
        None,
        alias="SignatureAttachmentId",
        description="ID of an uploaded signature attachment (for e-signature workflows).",
    )
    unable_obtain_signature_note_id: Optional[Int64] = Field(
        None,
        alias="UnableObtainSignatureNoteId",
        description="ID of a note explaining why a signature couldn't be obtained.",
    )
    unable_obtain_signature_note_document_id: Optional[str] = Field(
        None,
        alias="UnableObtainSignatureNoteDocumentId",
        description="Document ID associated with the note for unable to obtain signature.",
    )
    techs_count: Optional[Int32] = Field(
        default=1,
        alias="TechsCount",
        description="Number of technicians checking out with this action. Defaults to 1.",
    )

    @classmethod
    def create_repair_checkout_user(
        cls,
        user_id: int,
        check_out_time: DateTime | None,
        primary_status: Optional[PrimaryStatus] = None,
        extended_status: Optional[ExtendedStatus] = None,
        action_status: Optional[WorkActivityActionStatus] = None,
        resolution: Optional[str] = None,
    ):
        """
        Factory method to create a checkout request for a repair activity with a specific user ID.
        """
        return cls(
            work_type_id=1,
            user_id=user_id,
            primary_status=primary_status,
            extended_status=extended_status,
            action_status=action_status,
            resolution=resolution,
            check_out_time=check_out_time,
        )

    @classmethod
    def create_repair_checkout_flag_completed_pending(
        cls,
        user_id: int | None,
        check_out_time: DateTime | None,
        primary_status: Optional[PrimaryStatus] = PrimaryStatus.COMPLETED,
        extended_status: Optional[ExtendedStatus] = ExtendedStatus.PENDING_CONFIRMATION,
        action_status: Optional[WorkActivityActionStatus] = None,
        resolution: Optional[str] = None,
        check_out_all: Optional[bool] = True,
    ):
        """
        Factory method to create a checkout request for a completed activity with pending confirmation.
        """
        return cls(
            work_type_id=1,
            user_id=user_id,
            primary_status=primary_status,
            extended_status=extended_status,
            action_status=action_status,
            resolution=resolution,
            check_out_time=check_out_time,
            check_out_all=check_out_all,
        )
