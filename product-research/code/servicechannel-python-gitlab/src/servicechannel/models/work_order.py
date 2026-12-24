from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional, Self

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .asset import AssetResponse
from .attachment import AttachmentsDescriptor
from .common import Currency, RefrigerantUseReasonCode
from .invoice import Invoice
from .issue import IssueChoice, IssueTicketInformation
from .location import Location
from .note import NotesDescriptor
from .provider import Provider
from .subscriber import Subscriber
from .technician import Technician
from .types import (
    Byte,
    DateTime,
    Double,
    ExtendedStatus,
    Int32,
    PrimaryPascalCaseStatus,
    PrimaryStatus,
    RefrigerantRemovalStatus,
)
from .user import AssigneeUser
from .work_activity import (
    CreateWoAdditionalField,
    CreateWoAttachment,
    CreateWoContractInfo,
    CreateWoExtendedActionInfo,
    CreateWoIssueActionInfo,
    CreateWoMaterial,
)


class Label(BaseServiceChannelModel):
    """Represents a label applied to an entity (e.g., WorkOrder)."""

    id: Optional[Int32] = Field(None, alias="Id", description="Label ID.")
    text: Optional[str] = Field(None, alias="Text", description="Text of the label.")


class WorkOrderLabel(BaseServiceChannelModel):
    """Represents a label attached to a Work Order."""

    id: Optional[Int32] = Field(None, alias="Id")
    label: Optional[str] = Field(None, alias="Label")


class WorkorderStatusDescriptor(BaseServiceChannelModel):
    """Describes the primary and extended status of a Work Order."""

    # FIXME: inspect issues with ServiceChannel status naming. Sometimes
    # they use capitalised statuses, sometimes not..
    primary: PrimaryStatus = Field(
        alias="Primary",
        description="Primary status (e.g., 'OPEN', 'IN PROGRESS', 'COMPLETED').",
    )
    extended: Optional[
        Any
    ] = Field(  # This is probably almost always ExtendedStatus, however..
        "",
        alias="Extended",
        description="Extended status providing more detail (e.g., 'DISPATCHED', 'ON SITE').",
    )
    can_create_invoice: Optional[bool] = Field(
        None,
        alias="CanCreateInvoice",
        description="Indicates if an invoice can be created in this status.",
    )

    @property
    def status(self) -> str:
        """Returns the primary status."""
        return f"{self.primary}" + (f"/{self.extended}" if self.extended else "")

    @property
    def is_completed_confirmed(self):
        """Checks if the Work Order is ready to create an invoice."""
        lowercase = self.status.lower()
        return "completed" in lowercase and "confirmed" in lowercase

    @classmethod
    def of(
        cls,
        primary: PrimaryStatus,
        extended: Optional[ExtendedStatus] = None,
    ):
        """
        Creates a new WorkorderStatusDescriptor instance with the given primary and secondary statuses.
        """
        return cls(
            primary=primary,
            extended=extended or "",
        )


class WeatherEvent(BaseServiceChannelModel):
    """Represents a weather event associated with a WO."""

    id: Optional[Int32] = Field(None, alias="Id", description="Weather event ID.")
    name: Optional[str] = Field(
        None, alias="Name", description="Name of the weather event."
    )


class WorkOrder(BaseServiceChannelModel):
    """
    Represents a Work Order retrieved from the GET /workorders/{workorderId} endpoint.
    Uses snake_case internally and PascalCase/camelCase aliases for API interaction.
    """

    id: Int32 = Field(None, alias="Id", description="Work Order identifier.")
    number: Optional[str] = Field(
        None, alias="Number", description="Work Order Number provided by the provider."
    )
    purchase_number: Optional[str] = Field(
        None,
        alias="PurchaseNumber",
        description="Purchase number (PO) of the work order, often provided by the subscriber.",
    )
    subscriber: Optional[Subscriber] = Field(
        None,
        alias="Subscriber",
        description="Subscriber information associated with the work order.",
    )
    provider: Optional[Provider] = Field(
        None,
        alias="Provider",
        description="Provider information assigned to the work order.",
    )
    location: Optional[Location] = Field(
        None,
        alias="Location",
        description="Location information where the work is performed.",
    )
    location_id: Optional[Int32] = Field(
        None, alias="LocationId", description="Direct LocationId for easier access."
    )
    status: Optional[WorkorderStatusDescriptor] = Field(
        None,
        alias="Status",
        description="Current status of the work order (Primary and Extended).",
    )
    issue_ticket_info: Optional[IssueTicketInformation] = Field(
        None,
        alias="IssueTicketInfo",
        description="Information related to the issue list/ticket creation.",
    )
    caller: Optional[str] = Field(
        None,
        alias="Caller",
        description="Name of the person who reported the issue/called in the work order.",
    )
    created_by: Optional[str] = Field(
        None,
        alias="CreatedBy",
        description="Username or identifier of the user who created the work order.",
    )
    call_date: Optional[DateTime] = Field(
        None,
        alias="CallDate",
        description="Date and time the work order was created/called in (UTC).",
    )
    call_date_dto: Optional[DateTime] = Field(
        None,
        alias="CallDate_DTO",  # API uses underscore
        description="Date and time the work order was created/called in, with timezone offset.",
    )
    reassign_date: Optional[DateTime] = Field(
        None,
        alias="ReassignDate",
        description="Date and time the work order was last reassigned.",
    )
    reassign_date_dto: Optional[DateTime] = Field(
        None,
        alias="ReassignDate_DTO",
        description="Reassign date with timezone offset.",
    )  # API uses underscore
    location_open_date: Optional[str] = Field(
        None, alias="LocationOpenDate", description="Opening date of the location."
    )  # Consider datetime parsing
    location_remodel_date: Optional[str] = Field(
        None, alias="LocationRemodelDate", description="Remodel date of the location."
    )  # Consider datetime parsing
    estimated_completion_date: Optional[DateTime] = Field(
        None,
        alias="EstimatedCompletionDate",
        description="Original estimated completion date.",
    )
    original_estimated_completion_date: Optional[DateTime] = Field(
        None,
        alias="OriginalEstimatedCompletionDate",
        description="Potentially redundant, clarify usage if needed.",
    )
    projected_completion_date: Optional[DateTime] = Field(
        None,
        alias="ProjectedCompletionDate",
        description="Current projected completion date.",
    )
    original_projected_completion_date: Optional[DateTime] = Field(
        None,
        alias="OriginalProjectedCompletionDate",
        description="Original projected completion date before updates.",
    )
    original_projected_completion_date_dto: Optional[DateTime] = Field(
        None,
        alias="OriginalProjectedCompletionDate_DTO",
        description="Original projected completion date with timezone offset.",
    )
    priority: Optional[str] = Field(
        None,
        alias="Priority",
        description="Priority level of the work order (e.g., 'P1 - 4 Hours', 'Normal').",
    )
    trade: Optional[str] = Field(
        None,
        alias="Trade",
        description="Trade associated with the work order (e.g., 'HVAC', 'Plumbing').",
    )
    trade_id: Optional[Int32] = Field(
        None, alias="TradeId", description="Numeric ID of the trade."
    )
    approval_code: Optional[str] = Field(
        None,
        alias="ApprovalCode",
        description="Approval code associated with the work order.",
    )
    scheduled_date: Optional[DateTime] = Field(
        None,
        alias="ScheduledDate",
        description="Date and time the work is scheduled to be performed.",
    )
    scheduled_date_dto: Optional[DateTime] = Field(
        None,
        alias="ScheduledDate_DTO",
        description="Scheduled date with timezone offset.",
    )  # API uses underscore
    completed_date: Optional[DateTime] = Field(
        None,
        alias="CompletedDate",
        description="Date and time the work order was marked as completed.",
    )
    completed_date_dto: Optional[DateTime] = Field(
        None,
        alias="CompletedDate_DTO",
        description="Completed date with timezone offset.",
    )  # API uses underscore
    expiration_date: Optional[DateTime] = Field(
        None,
        alias="ExpirationDate",
        description="Date and time the work order expires if not completed.",
    )
    expiration_date_dto: Optional[DateTime] = Field(
        None,
        alias="ExpirationDate_DTO",
        description="Expiration date with timezone offset.",
    )  # API uses underscore
    original_eta: Optional[DateTime] = Field(
        None, alias="OriginalEta", description="Original Estimated Time of Arrival."
    )
    original_eta_dto: Optional[DateTime] = Field(
        None, alias="OriginalEta_DTO", description="Original ETA with timezone offset."
    )  # API uses underscore
    updated_date: Optional[DateTime] = Field(
        None,
        alias="UpdatedDate",
        description="Date and time the work order was last updated.",
    )
    updated_date_dto: Optional[DateTime] = Field(
        None,
        alias="UpdatedDate_DTO",
        description="Last updated date with timezone offset.",
    )  # API uses underscore
    created_date: Optional[DateTime] = Field(
        None,
        alias="CreatedDate",
        description="Date and time the work order record was created in the system.",
    )
    created_date_dto: Optional[DateTime] = Field(
        None, alias="CreatedDate_DTO", description="Created date with timezone offset."
    )  # API uses underscore
    description: Optional[str] = Field(
        None,
        alias="Description",
        description="Detailed description of the problem or work required.",
    )
    category_id: Optional[Int32] = Field(
        None, alias="CategoryId", description="Numeric ID of the category."
    )
    category: Optional[str] = Field(
        None,
        alias="Category",
        description="Category of the work order (e.g., 'Repair', 'Maintenance').",
    )
    nte: Optional[Double] = Field(
        None, alias="Nte", description="Not-To-Exceed amount for the work order cost."
    )
    tax: Optional[Double] = Field(None, alias="Tax", description="Primary tax amount.")
    tax2: Optional[Double] = Field(
        None,
        alias="Tax2",
        description="Secondary tax amount (e.g., GST/PST in Canada).",
    )
    tax2_type: Optional[str] = Field(
        None, alias="Tax2Type", description="Type or name of the secondary tax."
    )
    price: Optional[Double] = Field(
        None, alias="Price", description="Subtotal price before taxes."
    )
    currency: Optional[Currency] = Field(
        None,
        alias="Currency",
        description="Currency details for the financial amounts.",
    )
    problem_code: Optional[str] = Field(
        None, alias="ProblemCode", description="Specific code identifying the problem."
    )
    invoice: Optional[Invoice] = Field(
        None, alias="Invoice", description="Associated invoice details, if invoiced."
    )
    resolution: Optional[str] = Field(
        None, alias="Resolution", description="Description of the resolution provided."
    )
    asset: Optional[AssetResponse] = Field(
        None,
        alias="Asset",
        description="Primary asset associated with the work order (use Assets list for multiple).",
    )
    assets: Optional[List[AssetResponse]] = Field(
        None,
        alias="Assets",
        description="List of assets associated with the work order.",
    )
    asset_count: Optional[Int32] = Field(
        None,
        alias="AssetCount",
        description="Count of assets associated with the work order.",
    )
    attachments: Optional[AttachmentsDescriptor] = Field(
        None,
        alias="Attachments",
        description="Descriptor for attachments (count). Use separate endpoint for details.",
    )
    notes: Optional[NotesDescriptor] = Field(
        None,
        alias="Notes",
        description="Descriptor for notes (count, last note). Use separate endpoint for details.",
    )
    posted_id: Optional[Int32] = Field(
        None,
        alias="PostedId",
        description="ID related to posting status, if applicable.",
    )
    # linked_work_orders: Optional[List[IdentityObject]] = Field(None, alias='LinkedWorkOrders', description="List of work orders linked *to* this one (Parent).") # Definition Missing
    # linked_in_work_orders: Optional[List[IdentityObject]] = Field(None, alias='LinkedInWorkOrders', description="List of work orders this one is linked *from* (Child/FollowUp).") # Definition Missing
    is_check_in_denied: Optional[bool] = Field(
        False,
        alias="IsCheckInDenied",
        description="Indicates if the last check-in attempt was denied.",
    )
    check_in_denied_reason: Optional[str] = Field(
        None,
        alias="CheckInDeniedReason",
        description="Reason for the last check-in denial.",
    )
    recall_work_order: Optional[Int32] = Field(
        None,
        alias="RecallWorkOrder",
        description="ID of the work order this one is a recall for.",
    )
    is_invoiced: Optional[bool] = Field(
        None,
        alias="IsInvoiced",
        description="Indicates if the work order has been invoiced.",
    )  # readOnly
    is_expired: Optional[bool] = Field(
        False,
        alias="IsExpired",
        description="Indicates if the work order has passed its expiration date.",
    )
    is_enabled_for_mobile: Optional[bool] = Field(
        False,
        alias="IsEnabledForMobile",
        description="Indicates if the work order is enabled for mobile app usage.",
    )
    has_work_activity: Optional[bool] = Field(
        False,
        alias="HasWorkActivity",
        description="Indicates if there are any recorded work activities (check-ins/outs).",
    )
    source: Optional[str] = Field(
        None,
        alias="Source",
        description="Source system or method of work order creation (e.g., 'API', 'Dashboard').",
    )
    closing_authorization_number: Optional[Int32] = Field(
        None,
        alias="ClosingAuthorizationNumber",
        description="Authorization number required for closing, if applicable.",
    )
    caller_id: Optional[Int32] = Field(
        None, alias="CallerId", description="ID of the caller user, if applicable."
    )
    auto_complete: Optional[bool] = Field(
        False,
        alias="AutoComplete",
        description="Indicates if the work order is set for auto-completion.",
    )
    labels: Optional[List[WorkOrderLabel]] = Field(
        None, alias="Labels", description="List of labels applied to the work order."
    )
    auto_invoice: Optional[bool] = Field(
        False,
        alias="AutoInvoice",
        description="Indicates if the work order is set for auto-invoicing.",
    )
    assignee: Optional[AssigneeUser] = Field(
        None,
        alias="Assignee",
        description="User assigned to handle/oversee the work order.",
    )
    project_id: Optional[Int32] = Field(
        None, alias="ProjectId", description="ID of an associated project, if any."
    )
    frequency_id: Optional[Int32] = Field(
        None,
        alias="FrequencyId",
        description="ID related to planned maintenance frequency, if applicable.",
    )
    service_id: Optional[Int32] = Field(
        None,
        alias="ServiceId",
        description="ID related to a specific service, if applicable.",
    )
    weather_event: Optional[WeatherEvent] = Field(
        None,
        alias="WeatherEvent",
        description="Associated weather event, if applicable.",
    )
    work_flow_type: Optional[Int32] = Field(
        None,
        alias="WorkFlowType",
        description="Type ID related to a specific workflow.",
    )
    projected_completion_date_dto: Optional[DateTime] = Field(
        None,
        alias="ProjectedCompletionDate_DTO",
        # API uses underscore
        description="Projected completion date with timezone offset.",
    )
    moe_number: Optional[str] = Field(
        None,
        alias="MoeNumber",
        description="MOE (Maintenance of Effort) number, if applicable.",
    )
    service_now_id: Optional[str] = Field(
        None, alias="ServiceNowId", description="ServiceNow ticket ID, if integrated."
    )
    gl_code: Optional[str] = Field(
        None,
        alias="GlCode",
        description="General Ledger code associated with the work order.",
    )
    additional_approval_codes: Optional[List[str]] = Field(
        None,
        alias="AdditionalApprovalCodes",
        description="List of additional approval codes.",
    )
    technician: Optional[Technician] = Field(
        None,
        alias="Technician",
        description="Details of the assigned technician, if applicable.",
    )
    issue_choice: Optional[IssueChoice] = Field(
        None,
        alias="IssueChoice",
        description="Details related to the specific issue choice selected during creation.",
    )
    refrigerant_was_used: Optional[Int32] = Field(
        None,
        alias="RefrigerantWasUsed",
        description="Indicates refrigerant usage status (e.g., 0=No, 1=Yes, 2=Enter Later).",
    )
    has_verbal_approval: Optional[bool] = Field(
        False,
        alias="HasVerbalApproval",
        description="Indicates if verbal approval was obtained.",
    )

    fetched_at_utc: datetime.datetime = Field(
        default_factory=lambda: datetime.datetime.now(tz=datetime.timezone.utc),
    )

    @property
    def sf_matching_number(self) -> str:
        return str(self.id)

    @property
    def notes_count(self) -> int:
        if self.notes is None or self.notes.count is None:
            return 0
        return self.notes.count.total or 0

    @property
    def sc_work_order_view_url(self) -> str:
        return f"https://www.servicechannel.com/sc/wo/Workorders/index?id={self.id}"

    @property
    def last_note(self) -> Optional[str]:
        if self.notes is None or self.notes.last is None:
            return None
        return self.notes.last.pretty_print


class CreateWoMaterialsUsed(BaseServiceChannelModel):
    """Represents refrigerant or inventory parts used, logged during WO creation (uncommon?)."""

    asset_id: Optional[Int32] = Field(
        None, alias="AssetId", description="ID of the asset the material was used on."
    )
    rec_id: Optional[Int32] = Field(
        None, alias="RecId", description="Record ID (specific context unknown)."
    )
    quantity: Optional[Double] = Field(
        None, alias="Quantity", description="Quantity used."
    )
    unit_cost: Optional[Double] = Field(
        None, alias="UnitCost", description="Cost per unit."
    )
    is_refrigerant: bool = Field(
        False,
        alias="IsRefrigerant",
        description="Indicates if this item is a refrigerant.",
    )
    is_inventory_part: bool = Field(
        False,
        alias="IsInventoryPart",
        description="Indicates if this is an inventory part.",
    )
    use_date: Optional[DateTime] = Field(
        None, alias="UseDate", description="Date and time the material was used."
    )
    use_date_str: Optional[str] = Field(
        None, alias="UseDateStr", description="String representation of the use date."
    )
    reason_code: Optional[Int32] = Field(
        None, alias="ReasonCode", description="Reason code ID (legacy?)."
    )
    reason_code_id: Optional[Int32] = Field(
        None, alias="ReasonCodeId", description="ID of the reason code for usage."
    )
    part_number: Optional[str] = Field(
        None, alias="PartNumber", description="Part number."
    )
    part_name: Optional[str] = Field(None, alias="PartName", description="Part name.")
    part_group: Optional[str] = Field(
        None, alias="PartGroup", description="Part group name."
    )
    part_group_id: Optional[Int32] = Field(
        None, alias="PartGroupId", description="Part group ID."
    )
    supplier_name: Optional[str] = Field(
        None, alias="SupplierName", description="Supplier name."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the usage."
    )
    refrigerant_charge_options_id: Optional[Int32] = Field(
        None,
        alias="RefrigerantChargeOptionsId",
        description="ID related to refrigerant charge options.",
    )
    refrigerant_charge_vendor: Optional[str] = Field(
        None,
        alias="RefrigerantChargeVendor",
        description="Vendor related to refrigerant charge.",
    )
    inventory_location_id: Optional[Int32] = Field(
        None, alias="InventoryLocationId", description="ID of the inventory location."
    )
    inventory_location_guid: Optional[str] = Field(
        None,
        alias="InventoryLocationGuid",
        description="GUID of the inventory location.",
    )
    inventory_part_id: Optional[Int32] = Field(
        None, alias="InventoryPartId", description="ID of the inventory part used."
    )
    refrigerant_use_reason: Optional[RefrigerantUseReasonCode] = Field(
        None,
        alias="RefrigerantUseReason",
        description="Detailed reason for refrigerant usage.",
    )
    refrigerant_removal_status: Optional[RefrigerantRemovalStatus] = Field(
        None,
        alias="RefrigerantRemovalStatus",
        description="Status of removed refrigerant.",
    )  # Using Literal
    refrigerant_type_id: Optional[Int32] = Field(
        None, alias="RefrigerantTypeId", description="ID of the refrigerant type."
    )
    refrigerant_type_name: Optional[str] = Field(
        None, alias="RefrigerantTypeName", description="Name of the refrigerant type."
    )
    submit_moe_qty_exceeded: bool = Field(
        False,
        alias="SubmitMoeQtyExceeded",
        description="Flag related to MOE quantity exceeded.",
    )
    moe_number: Optional[str] = Field(
        None, alias="MoeNumber", description="MOE number, if applicable."
    )
    is_retrofit: Optional[Byte] = Field(
        None,
        alias="IsRetrofit",
        description="Indicates if this was part of a retrofit (byte/string '0' or '1').",
    )  # Byte field


class CreateWoStatus(BaseServiceChannelModel):
    """Initial status for the WO being created."""

    primary: PrimaryPascalCaseStatus | str = Field(
        ..., alias="Primary", description="Initial primary status (e.g., 'Open')."
    )  # Required, Using Literal
    extended: Optional[str] = Field(
        "",
        alias="Extended",
        description="Initial extended status (e.g., 'DISPATCHED').",
    )  # Required but can be empty string? Modeled as Optional[str]


class UpdateWoStatusAction(BaseServiceChannelModel):
    """Represents a request to update the status of a Work Order."""

    status: WorkorderStatusDescriptor = Field(
        ..., alias="Status", description="New status for the Work Order."
    )

    @classmethod
    def completed_pending_confirmation(cls) -> Self:
        return cls(
            status=WorkorderStatusDescriptor.of(
                PrimaryStatus.COMPLETED,
                ExtendedStatus.PENDING_CONFIRMATION,
            )
        )

    @classmethod
    def of(cls, primary: PrimaryStatus, extended: ExtendedStatus) -> Self:
        return cls(
            status=WorkorderStatusDescriptor.of(
                primary=primary,
                extended=extended,
            )
        )


class UpdateWoStatusResponse(BaseServiceChannelModel):
    """Represents the response from updating the status of a Work Order."""

    result: str
    id: int


class CreateWorkOrderAction(BaseServiceChannelModel):
    """
    Represents the request body for creating a new Work Order via POST /workorders.
    """

    # --- Core WO Identifiers & Details ---
    number: Optional[str] = Field(
        None,
        alias="Number",
        description="Optional Work Order Number (provider assigned).",
    )
    purchase_number: Optional[str] = Field(
        None,
        alias="PurchaseNumber",
        description="Optional Purchase Order Number (subscriber assigned).",
    )
    contract_info: CreateWoContractInfo = Field(
        ...,
        alias="ContractInfo",
        description="Required details about subscriber, location, trade, etc.",
    )  # Required
    category: str = Field(
        ...,
        alias="Category",
        description="Required broad work category (e.g., 'Maintenance', 'Repair').",
    )  # Required
    priority: str = Field(
        ...,
        alias="Priority",
        description="Required priority level (e.g., 'Normal', 'Emergency').",
    )  # Required
    nte: Double = Field(
        ..., alias="Nte", description="Required Not-To-Exceed amount."
    )  # Required
    # Note: API doc says CallDate is string, but DateTime is more practical. API likely expects ISO format.
    call_date: DateTime = Field(
        ...,
        alias="CallDate",
        description="Required date/time the issue was reported/called in.",
    )  # Required
    description: str = Field(
        ...,
        alias="Description",
        description="Required detailed description of the problem.",
    )  # Required
    problem_code: Optional[str] = Field(
        None,
        alias="ProblemCode",
        description="Required problem code matching an Issue List entry.",
    )
    status: Optional[CreateWoStatus] = Field(
        None,
        alias="Status",
        description="Required initial status (Primary and optional Extended).",
    )
    issue_request_info: Optional[CreateWoIssueActionInfo] = Field(
        None,
        alias="IssueRequestInfo",
        description="Required details about the selected issue (AreaId, etc.).",
    )

    # --- Optional WO Details ---
    has_truncated_description: bool = Field(
        False,
        alias="HasTruncatedDescription",
        description="Flag if the description was truncated.",
    )
    comment: Optional[str] = Field(
        None, alias="Comment", description="Optional comments for the work order."
    )
    setup_id: Optional[Int32] = Field(
        None,
        alias="SetupId",
        description="Optional Dashboard ID if created via specific dashboard.",
    )
    asset_id: Optional[Int32] = Field(
        None,
        alias="AssetId",
        description="Optional Asset ID if the WO is linked to a specific asset.",
    )
    replace_asset: bool = Field(
        False,
        alias="ReplaceAsset",
        description="Flag if this WO involves replacing the specified asset.",
    )
    caller_name: Optional[str] = Field(
        None,
        alias="CallerName",
        description="Optional name of the person reporting the issue.",
    )
    category_id: Optional[Int32] = Field(
        None,
        alias="CategoryId",
        description="Optional Category ID (often derived from Category name).",
    )
    scheduled_date: Optional[DateTime] = Field(
        None,
        alias="ScheduledDate",
        description="Optional scheduled date for the service.",
    )
    completed_date: Optional[DateTime] = Field(
        None,
        alias="CompletedDate",
        description="Optional completion date (uncommon on creation).",
    )
    problem_source: Optional[str] = Field(
        None,
        alias="ProblemSource",
        description="Optional source of the problem report.",
    )
    recall_work_order: Optional[Int32] = Field(
        None,
        alias="RecallWorkOrder",
        description="Optional ID of a previous WO this one is recalling.",
    )
    service_now_id: Optional[str] = Field(
        None,
        alias="ServiceNowId",
        description="Optional ServiceNow ticket ID for integration.",
    )
    currency_id: Optional[Int32] = Field(
        None,
        alias="CurrencyId",
        description="Optional currency ID (defaults to USD/subscriber default).",
    )
    followup_work_order: Optional[Int32] = Field(
        None,
        alias="FollowupWorkOrder",
        description="Optional ID of a WO this one is following up on.",
    )
    approval_code: Optional[str] = Field(
        None, alias="ApprovalCode", description="Optional primary approval code."
    )
    extended_info: Optional[CreateWoExtendedActionInfo] = Field(
        None,
        alias="ExtendedInfo",
        description="Optional extended settings like expiration, auto-flags.",
    )
    ignore_attachments_required_flag: bool = Field(
        False,
        alias="IgnoreAttachmentsRequiredFlag",
        description="Flag to bypass attachment requirement checks.",
    )
    api_request: bool = Field(
        True,
        alias="ApiRequest",
        description="Flag typically set to true for API requests.",
    )  # Defaulting to True might be sensible
    issue_list_header_id: Optional[Int32] = Field(
        None,
        alias="IssueListHeaderId",
        description="Optional ID linking to a specific Issue List header.",
    )
    proposed_nte: Optional[Double] = Field(
        None,
        alias="ProposedNte",
        description="Optional proposed NTE amount (e.g., for quote requests).",
    )
    notify_provider: bool = Field(
        True,
        alias="NotifyProvider",
        description="Flag to control provider notification (default likely True).",
    )  # Defaulting to True
    is_dashboard_request: bool = Field(
        False,
        alias="IsDashboardRequest",
        description="Flag indicating creation source.",
    )
    floor_plans_image_path: Optional[str] = Field(
        None,
        alias="FloorPlansImagePath",
        description="Optional path to related floor plan image.",
    )
    assignee_user_id: Optional[Int32] = Field(
        None,
        alias="AssigneeUserId",
        description="Optional user ID to assign the WO to.",
    )
    project_id: Optional[Int32] = Field(
        None,
        alias="ProjectId",
        description="Optional Project ID for linking to projects.",
    )
    weather_type_id: Optional[Int32] = Field(
        None,
        alias="WeatherTypeId",
        description="Optional ID to associate with a weather event.",
    )
    label_id: Optional[Int32] = Field(
        None, alias="LabelId", description="Optional primary Label ID."
    )
    labels: Optional[List[str]] = Field(
        None, alias="Labels", description="Optional list of label names to apply."
    )
    additional_approval_codes_list: Optional[Dict[str, str]] = Field(
        None,
        alias="AdditionalApprovalCodesList",
        description="Dictionary of additional approval codes (SetupId as key).",
    )
    lease_note: Optional[str] = Field(
        None, alias="LeaseNote", description="Optional note related to leasing."
    )
    user_name: Optional[str] = Field(
        None,
        alias="UserName",
        description="Optional username of the creator (often context-based).",
    )
    user_id: Optional[Int32] = Field(
        None,
        alias="UserId",
        description="Optional user ID of the creator (often context-based).",
    )
    work_flow_type_id: Optional[Int32] = Field(
        None, alias="WorkFlowTypeId", description="Optional ID for a specific workflow."
    )
    estimated_completion_date: Optional[DateTime] = Field(
        None,
        alias="EstimatedCompletionDate",
        description="Optional initial estimated completion date.",
    )

    # --- Optional Lists ---
    attachments: Optional[List[CreateWoAttachment]] = Field(
        None, alias="Attachments", description="Optional list of attachments to add."
    )
    materials: Optional[List[CreateWoMaterial]] = Field(
        None,
        alias="Materials",
        description="Optional list of materials requested/pre-approved.",
    )
    materials_used: Optional[List[CreateWoMaterialsUsed]] = Field(
        None,
        alias="MaterialsUsed",
        description="Optional list of refrigerant/inventory parts used.",
    )
    additional_fields: Optional[List[CreateWoAdditionalField]] = Field(
        None,
        alias="AdditionalFields",
        description="Optional list of additional fields from troubleshooting.",
    )


class CreateWoResponse(BaseServiceChannelModel):
    id: int = Field(..., description="Unique identifier of the created work order.")
    warning: Optional[str] = Field(
        None,
        alias="Warning",
        description="Warning message if any issues occurred during creation.",
    )
