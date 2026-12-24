from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import AddAttachmentActionType, DateTime, Double, Float, Int32
from .user import LevelInfo


class CreateWorkActivityAction(BaseServiceChannelModel):
    """
    Represents the request body for creating a new work activity via
    POST /workorders/{workorderId}/workactivities.
    """

    # Note: The API example request shows WorkTypeId as a string ("1"),
    # but the model definition and example value show it as an integer (0).
    # Using Int32 based on the formal model definition.
    work_type_id: Int32 = Field(
        ...,  # Indicates this field is required
        alias="WorkTypeId",
        description="Identifier for the type of work performed (e.g., Repair, Travel, or custom type ID).",
    )
    check_in_date: DateTime = Field(
        ...,  # Indicates this field is required
        alias="CheckInDate",
        description="The date and time the technician started the activity (UTC).",
    )
    check_out_date: DateTime = Field(
        ...,  # Indicates this field is required
        alias="CheckOutDate",
        description="The date and time the technician finished the activity (UTC).",
    )
    name: Optional[str] = Field(
        None,  # Optional field
        alias="Name",
        description=(
            "Name of the technician performing the work. "
            "Defaults to the API caller's name if omitted. "
            "Requires specific permissions to set explicitly."
        ),
    )

    @classmethod
    def create(cls, check_in_date, check_out_date, tech_name: str | None = None):
        return cls(
            work_type_id=1,
            check_in_date=check_in_date,
            check_out_date=check_out_date,
            name=tech_name,
        )


class CreateWorkActivityResponse(BaseServiceChannelModel):
    """
    Represents the response body for creating a new work activity via
    POST /workorders/{workorderId}/workactivities.
    """
    id: Optional[Int32] = Field(
        None,
        alias="Id",
        description="The unique numeric identifier of the work activity.",
    )


class UpdateWorkActivityAction(BaseServiceChannelModel):
    """
    Represents the request body for updating an existing work activity via
    PUT /workorders/{workorderId}/workactivities/{workActivityId}.
    """

    check_in_date: DateTime = Field(
        ...,  # Indicates this field is required
        alias="CheckInDate",
        description="The date and time the technician started the activity (UTC).",
    )
    check_out_date: DateTime = Field(
        ...,  # Indicates this field is required
        alias="CheckOutDate",
        description="The date and time the technician finished the activity (UTC).",
    )
    name: Optional[str] = Field(
        None,  # Optional field
        alias="Name",
        description=(
            "Name of the technician performing the work. "
            "Defaults to the API caller's name if omitted. "
            "Requires specific permissions to set explicitly."
        ),
    )


class CreateWoAdditionalField(BaseServiceChannelModel):
    """Represents an additional field (name-value pair) for WO creation, often from interactive troubleshooting."""

    name: Optional[str] = Field(
        None, alias="Name", description="Additional Field Name."
    )
    value: Optional[str] = Field(
        None, alias="Value", description="Additional Field Value."
    )


class CreateWoAttachment(BaseServiceChannelModel):
    """Represents an attachment to be added during WO creation."""

    # Note: Similar to AddInvoiceAttachmentAction but has Type and MediaType

    name: Optional[str] = Field(
        None, alias="Name", description="Filename of the attachment."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the attachment."
    )
    path: Optional[str] = Field(
        None, alias="Path", description="Path or reference to the attachment content."
    )
    type: Optional[AddAttachmentActionType] = Field(
        None,
        alias="Type",
        description="Type of attachment source (File or RemoteStorage).",
    )  # Using Literal
    media_type: Optional[str] = Field(
        None,
        alias="MediaType",
        description="Mime type of the attachment (e.g., 'image/jpeg').",
    )
    visibility: Optional[Int32] = Field(
        None,
        alias="Visibility",
        description="Visibility level (e.g., 1: Provider Only, 2: Client Only, 3: Subscriber Only). Null might mean Public/Default.",
    )
    is_invoice_digital_copy: bool = Field(
        False,
        alias="IsInvoiceDigitalCopy",
        description="Mark attachment as an Invoice Digital Copy (likely not relevant for WO creation but included per spec).",
    )
    is_location_attachment: bool = Field(
        False,
        alias="IsLocationAttachment",
        description="Indicates if the attachment is copied from the location.",
    )


class CreateWoContractInfo(BaseServiceChannelModel):
    """Defines the core contract details for WO creation: who, where, what."""

    subscriber_id: Optional[Int32] = Field(
        None,
        alias="SubscriberId",
        description="Subscriber ID (Required for provider requests).",
    )  # Required conditionally
    location_id: Optional[Int32] = Field(
        None,
        alias="LocationId",
        description="Location ID (Required if StoreId not passed or AssetId doesn't define location).",
    )  # Required conditionally
    store_id: Optional[str] = Field(
        None,
        alias="StoreId",
        description="Store ID (Optional, alternative to LocationId).",
    )
    provider_id: Optional[Int32] = Field(
        None,
        alias="ProviderId",
        description="Provider ID (Optional, system attempts default if omitted).",
    )
    trade_name: Optional[str] = Field(
        None,
        alias="TradeName",
        description="Trade Name (Required if AssetId doesn't define trade).",
    )  # Required conditionally


class CreateWoDispatchSettingsInfo(BaseServiceChannelModel):
    """Email notification settings for WO creation."""

    notification_disabled: bool = Field(
        False,
        alias="NotificationDisabled",
        description="Turns on/off email notification.",
    )
    email_header: Optional[str] = Field(
        None, alias="EmailHeader", description="Custom email header text."
    )
    send_alert_to_fm: bool = Field(
        False,
        alias="SendAlertToFM",
        description="Flag to send an alert to the Facility Manager.",
    )
    show_last_service_call: bool = Field(
        False,
        alias="ShowLastServiceCall",
        description="Flag to include last service call info in notifications.",
    )
    is_test: bool = Field(
        False,
        alias="IsTest",
        description="Flag indicating if this is a test WO creation.",
    )
    cc_recipients: Optional[str] = Field(
        None,
        alias="CcRecipients",
        description="Email addresses for CC recipients (comma-separated?).",
    )
    invalid_recipients: Optional[str] = Field(
        None,
        alias="InvalidRecipients",
        description="List of invalid recipients found during processing.",
    )  # Read-only?


class CreateWoExtendedActionInfo(BaseServiceChannelModel):
    """Extended, less common parameters for WO creation."""

    expiration_date: Optional[DateTime] = Field(
        None,
        alias="ExpirationDate",
        description="Date the WO expires if not completed.",
    )
    grace_period: Optional[Int32] = Field(
        None, alias="GracePeriod", description="Grace period in days after expiration."
    )
    tax: Optional[Double] = Field(
        None, alias="Tax", description="Primary tax amount (usually calculated)."
    )
    tax2: Optional[Double] = Field(
        None, alias="Tax2", description="Secondary tax amount (usually calculated)."
    )
    tax2_type: Optional[str] = Field(
        None, alias="Tax2Type", description="Type/name of the secondary tax."
    )
    price: Optional[Double] = Field(
        None,
        alias="Price",
        description="Subtotal price before taxes (usually calculated from NTE).",
    )
    auto_invoice: bool = Field(
        False,
        alias="AutoInvoice",
        description="Flag to enable auto-invoicing upon completion.",
    )
    caller_id_match: bool = Field(
        False,
        alias="CallerIdMatch",
        description="Flag related to caller ID validation.",
    )
    auto_complete: bool = Field(
        False, alias="AutoComplete", description="Flag to enable auto-completion."
    )
    auto_dispatch: bool = Field(
        False, alias="AutoDispatch", description="Flag to enable auto-dispatch."
    )
    is_transfer_asset: bool = Field(
        False,
        alias="IsTransferAsset",
        description="Indicates if the WO involves transferring an asset.",
    )
    new_location_id_for_asset_transfer: Optional[Int32] = Field(
        None,
        alias="NewLocationIdForAssetTransfer",
        description="Target Location ID for asset transfer.",
    )
    asset_transfer_code: Optional[Int32] = Field(
        None,
        alias="AssetTransferCode",
        description="Reason code ID for asset transfer.",
    )


class CreateWoIssueActionInfo(BaseServiceChannelModel):
    """Details about the specific issue selected from the Issue List."""

    area_id: Int32 = Field(
        ..., alias="AreaId", description="UID of the problem area (Required)."
    )  # Required
    extended_area_name: Optional[str] = Field(
        None,
        alias="ExtendedAreaName",
        description="Optional area name override/detail.",
    )
    problem_type: Optional[str] = Field(
        None, alias="ProblemType", description="Type of problem selected."
    )
    asset_type: Optional[str] = Field(
        None, alias="AssetType", description="Type of asset selected in the issue list."
    )


class CreateWoMaterial(BaseServiceChannelModel):
    """Represents a material item requested during WO creation (often for pre-approval)."""

    quantity: Optional[Float] = Field(
        None, alias="Quantity", description="Quantity of the material."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the material."
    )
    price: Optional[Double] = Field(
        None, alias="Price", description="Estimated price per unit."
    )
    reason: Optional[str] = Field(
        None, alias="Reason", description="Reason for needing the material."
    )
    supplier_part_id: Optional[str] = Field(
        None, alias="SupplierPartId", description="Supplier's part identifier."
    )
    supplier_part_auxiliary_id: Optional[str] = Field(
        None,
        alias="SupplierPartAuxiliaryId",
        description="Auxiliary supplier part identifier.",
    )
    supplier_name: Optional[str] = Field(
        None, alias="SupplierName", description="Name of the supplier."
    )
    nte_multiplier: Optional[Double] = Field(
        None, alias="NteMultiplier", description="NTE multiplier for this material."
    )
    default_nte: Optional[Double] = Field(
        None, alias="DefaultNte", description="Default NTE for this material."
    )


class WorkActivityUser(BaseServiceChannelModel):
    """Represents the user details specifically associated with a WorkActivity."""

    id: Optional[Int32] = Field(None, alias="Id", description="User ID.")
    user_name: Optional[str] = Field(None, alias="UserName", description="Username.")
    # Included based on example response, might be redundant with UserName/FullName
    user_name_or_full_name: Optional[str] = Field(
        None, alias="UserNameOrFullName", description="Username or full name."
    )
    full_name: Optional[str] = Field(
        None, alias="FullName", description="User's full name."
    )
    email: Optional[str] = Field(
        None, alias="Email", description="User's email address."
    )
    level_info: Optional[LevelInfo] = Field(
        None,
        alias="LevelInfo",
        description="Detailed level and permission information for the user.",
    )


class WorkActivity(BaseServiceChannelModel):
    """
    Represents a work activity detailing labor performed on a work order.
    Returned by GET /odata/workorders({workorderId})/workactivities
    """

    id: Optional[Int32] = Field(
        None,
        alias="Id",
        description="The unique numeric identifier of the work activity.",
    )
    work_order_id: Optional[Int32] = Field(
        None,
        alias="WorkOrderId",
        description="The unique numeric identifier of the work order for which the work activity was reported.",
    )
    time_in: Optional[DateTime] = Field(
        None,
        alias="TimeIn",
        description="The date and time when the technician started work on the service request.",
    )
    time_out: Optional[DateTime] = Field(
        None,
        alias="TimeOut",
        description="The date and time when the technician finished work on the service request.",
    )
    is_time_edited: bool = Field(
        False,
        alias="IsTimeEdited",
        description="Indicates if the time of the labor performed was modified.",
    )
    user: Optional[WorkActivityUser] = Field(
        None,
        alias="User",
        description="Details of the user (technician) associated with this activity.",
    )
    caller_id: Optional[str] = Field(
        None,
        alias="CallerId",
        description="GPS coordinates, phone number (IVR), or null (manual entry) identifying the source of the check-in/out action.",
    )
    resolution_code: Optional[str] = Field(
        None,
        alias="ResolutionCode",
        description="The most recent status assigned to the work order by the technician during this activity.",
    )
    work_type: Optional[str] = Field(
        None,
        alias="WorkType",
        description="The type of activity performed (e.g., 'Repair', 'Travel', or custom types).",
    )
    has_check_in_info: bool = Field(
        False,
        alias="HasCheckInInfo",
        description="Indicates if a check-in was performed for the work activity.",
    )
    has_check_list_response: bool = Field(
        False,
        alias="HasCheckListResponse",
        description="Indicates if the technician answered checklist questions during this activity.",
    )
    techs_count: Optional[Int32] = Field(
        None,
        alias="TechsCount",
        description="The number of technicians who performed the work.",
    )
    name: Optional[str] = Field(
        None,
        alias="Name",
        description="The name of the technician who performed the work (may overlap with User.FullName).",
    )
    created_by: Optional[Int32] = Field(
        None,
        alias="CreatedBy",
        description="The user ID of the person who created the labor entry.",
    )
