from __future__ import annotations

import sys
from datetime import datetime
from enum import Enum, IntEnum

# Ensure Python 3.8+ for Literal and other modern typing features
if sys.version_info < (3, 8):
    raise RuntimeError("This script requires Python 3.8 or higher.")

# Type aliases for clarity
Int32 = int
Int64 = int
Double = float
Float = float
Byte = (
    str  # Keep Byte as str if the API/system expects string representations of numbers
)
DateTime = datetime


class CheckinAction(str, Enum):
    CHECK_IN = "CheckIn"
    CHECK_OUT = "CheckOut"


class LoginType(str, Enum):
    CREDENTIALS = "Credentials"
    PIN = "Pin"


class NoteType(str, Enum):
    SYSTEM_NOTE = "SystemNote"
    USERS_NOTE = "UsersNote"


class AttachmentType(str, Enum):
    UNDEFINED = "Undefined"
    WORK_ORDER = "WorkOrder"
    INVOICE = "Invoice"
    RFP = "Rfp"
    PROPOSAL = "Proposal"


class AssetTagStatus(str, Enum):
    UNKNOWN = "Unknown"
    NOT_AVAILABLE = "NotAvailable"
    NOT_VALIDATED = "NotValidated"
    PENDING_VALIDATION = "PendingValidation"
    VALIDATED = "Validated"


class WarrantyProviderType(str, Enum):
    FIXED = "Fixed"
    PRIMARY_RANKED = "PrimaryRanked"
    FIXED_RANKED = "FixedRanked"


class WarrantyExpirationType(str, Enum):
    FROM_PURCHASE_DATE = "FromPurchaseDate"
    FROM_INSTALL_DATE = "FromInstallDate"


class AddAttachmentActionType(str, Enum):
    FILE = "File"
    REMOTE_STORAGE = "RemoteStorage"


class CurrencyType(str, Enum):
    USD = "USD"
    CAD = "CAD"
    EUR = "EUR"
    GBP = "GBP"
    AUD = "AUD"
    # Add other currencies as needed


class AssetStatusType(IntEnum):
    """Represents the status of an asset."""

    IN_USE = 0
    OUT_FOR_REPAIR = 1
    REPLACEMENT_RECOMMENDED = 2
    REPAIRED = 3
    DOWN = 4
    INACTIVE = 5


class AssetUpdatesStatusType(IntEnum):
    """Represents the status of asset updates."""

    ATTRIBUTES_UPDATED_BY_PROVIDER = 0
    NEW_UNCONFIRMED = 1
    REJECTED = 2
    ASSET_CHANGE_CONFIRMED = 3


class AssetAttributeType(str, Enum):
    STRING = "String"
    INTEGER = "Integer"
    DATE = "Date"
    MONEY = "Money"
    CHOICE = "Choice"
    MULTIPLE_CHOICE = "MultipleChoice"
    BOOLEAN = "Boolean"


class AssetScanMethod(IntEnum):
    """Represents the method used for scanning an asset (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation
    METHOD_0 = 0
    METHOD_1 = 1
    METHOD_2 = 2
    METHOD_3 = 3


class AssetChangeType(IntEnum):
    """Represents the type of change made to an asset (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation
    CHANGE_0 = 0
    CHANGE_1 = 1
    CHANGE_2 = 2
    CHANGE_3 = 3


class AssetValidationType(IntEnum):
    """Represents the type of asset validation (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation
    VALIDATION_0 = 0
    VALIDATION_1 = 1
    VALIDATION_2 = 2
    VALIDATION_3 = 3


class PromptAssetAssociationType(IntEnum):
    """Controls when asset association is prompted (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation
    PROMPT_0 = 0
    PROMPT_1 = 1
    PROMPT_2 = 2
    PROMPT_3 = 3


class CreateAssetOnMobileType(IntEnum):
    """Controls asset creation permissions on mobile (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation
    CREATE_0 = 0
    CREATE_1 = 1
    CREATE_2 = 2
    CREATE_3 = 3


class YesNoByte(IntEnum):
    """Represents a Yes/No flag using integer values."""

    NO = 0
    YES = 1


class AttachmentsFlag(str, Enum):
    DEFAULT = "Default"
    WITH_ATTACHMENTS = "WithAttachments"
    WITHOUT_ATTACHMENTS = "WithoutAttachments"


class SortFieldAsset(str, Enum):
    NONE = "None"
    ASSET_TYPE = "AssetType"
    TRADE = "Trade"
    BRAND = "Brand"
    LAST_UPDATED_DATE = "LastUpdatedDate"
    ASSET_TAG = "AssetTag"
    MODEL_NO = "ModelNo"
    SERIAL_NO = "SerialNo"
    LOCATION = "Location"


class SortDirection(str, Enum):
    ASCENDING = "Ascending"
    DESCENDING = "Descending"


class RefrigerantRemovalStatus(str, Enum):
    DESTROYED = "Destroyed"
    REUSED = "Reused"
    RECLAIMED = "Reclaimed"
    BANKED = "Banked"
    CHARGE_LOST = "ChargeLost"
    SOLD = "Sold"


class IsRetrofitType(IntEnum):
    """Indicates if a refrigerant action was a retrofit (Placeholder)."""

    # TODO: Define meaningful names based on actual API documentation (e.g., NO, YES, UNKNOWN)
    TYPE_0 = 0
    TYPE_1 = 1
    TYPE_2 = 2


class RefrigerantUnitsOfMeasure(IntEnum):
    """Units of measure for refrigerants."""

    LBS_DECIMALS = 0  # Lbs/Decimals
    LBS_OZ = 1  # Lbs/Oz
    KG_GRAMS = 2  # Kg/Grams


class InventoryLocationSetting(IntEnum):
    """Determines allowed inventory locations."""

    TECH_AREA_ONLY = 0
    ANY_LOCATION = 1


class CalculationMethod(IntEnum):
    """Method for refrigerant leak rate calculation."""

    ANNUALIZED = 0
    ROLLING_AVERAGE = 1


class GenerateLeakInspectionOption(IntEnum):
    """Option for generating leak inspection work orders."""

    ALL_TYPES = 0
    ODS_ONLY = 1  # Ozone Depleting Substances only


class RtLimitedApplianceSetting(IntEnum):
    """Setting for limiting refrigerant tracking to specific locations."""

    ALL_LOCATIONS = 0
    LIMITED_LOCATIONS = 1


class PrimaryPascalCaseStatus(str, Enum):
    """
    ServiceChannel is terrible enough to not keep consistency
    with regards to status names.
    Ex. Almost everywhere 'IN PROGRESS' format is used,
    but when creating a work order, above doesn't work and 'InProgress' is required..
    """

    NO_STATUS_CHANGE = "NoStatusChange"
    WAITING_FOR_QUOTE = "WaitingForQuote"
    PARTS_ON_ORDER = "PartsOnOrder"
    NOT_SET = "NotSet"
    OPEN = "Open"
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    INCOMPLETE = "Incomplete"


class PrimaryStatus(str, Enum):
    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN PROGRESS"
    OPEN = "OPEN"
    NO_STATUS_CHANGE = (
        "NoStatusChange"  # SC api expects this pascalcase during the check-out..
    )


class ExtendedStatus(str, Enum):
    EMPTY = ""  # represents no extended status
    CANCELLED = "CANCELLED"
    CONFIRMED = "CONFIRMED"
    NO_CHARGE = "NO CHARGE"
    PENDING_CONFIRMATION = "PENDING CONFIRMATION"
    DISPATCH_CONFIRMED = "DISPATCH CONFIRMED"
    INCOMPLETE = "INCOMPLETE"
    ON_SITE = "ON SITE"
    PARTS_ON_ORDER = "PARTS ON ORDER"
    PROPOSAL_APPROVED = "PROPOSAL APPROVED"
    UNSATISFACTORY = "UNSATISFACTORY"
    WAITING_FOR_QUOTE = "WAITING FOR QUOTE"
    DECLINED = "DECLINED"


class WorkActivityCheckinType(str, Enum):
    COMMON = "Common"
    IVR = "Ivr"
    GPS = "Gps"


class WorkActivityActionStatus(str, Enum):
    COMPLETE = "Complete"
    CANCEL = "Cancel"


class UserType(str, Enum):
    CORPORATE = "Corporate"
    DASHBOARD = "Dashboard"
    SERVICE_CHANNEL = "ServiceChannel"


class DashboardUserFilterType(str, Enum):
    CORPORATE = "Corporate"
    ALL = "All"


class MlpWoType(IntEnum):
    """Type of Work Order in the MLP context."""

    ORIGIN = 0
    NEW = 1
    EXISTING = 2


class MlpAction(str, Enum):
    APPROVE = "Approve"
    REJECT = "Reject"
    ON_HOLD = "OnHold"
    RETURN = "Return"


class FeedOrderByField(str, Enum):
    TRACKING_NUMBER = "TrackingNumber"
    TRADE = "Trade"
    SCHEDULED_DATE = "ScheduledDate"
    VENDOR = "Vendor"
    PRIORITY = "Priority"
    CALLER = "Caller"
    STATUS = "Status"
    AREA = "Area"
    COMPLETION_DATE = "CompletionDate"
    FEEDBACK_LEFT = "FeedbackLeft"


class FeedbackAnswer(str, Enum):
    SATISFACTORY = "satisfactory"
    UNSATISFACTORY = "unsatisfactory"


class ProviderFeedbackSortBy(str, Enum):
    RECENT = "Recent"
    HIGHEST_SCORE_FIRST = "HighestScoreFirst"
    LOWEST_SCORE_FIRST = "LowestScoreFirst"


class ApprovalCodeType(str, Enum):
    LABOR = "Labor"
    TRAVEL = "Travel"
    MATERIAL = "Material"
    FREIGHT = "Freight"
    OTHER = "Other"
    TAX = "Tax"
    TAX2 = "Tax2"
    LINE_ITEM = "LineItem"
    FREIGHT_GENERATED = "FreightGenerated"


class InvoiceStatus(str, Enum):
    """Status of an invoice.
    Note: Enum member names replace ' ' with '_' where appropriate.
    """

    OPEN = "OPEN"
    HOLD = "HOLD"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PAID = "PAID"
    VOIDED = "VOIDED"
    DISPUTED = "DISPUTED"
    REVIEWED = "REVIEWED"
    PENDING = "PENDING"
    PENDING_EXTERNAL_APPROVAL = "PENDING EXTERNAL APPROVAL"
    APPROVED_FOR_PAYMENT = "APPROVED FOR PAYMENT"


class InvoiceRejectionReasonType(str, Enum):
    CUSTOM = "Custom"
    WORK_ORDER_NOT_INVOICEABLE = "WorkOrderNotInvoiceable"
    INVOICE_REQUIRES_CORRECTION = "InvoiceRequiresCorrection"
    OTHER = "Other"


class IssueListFieldType(str, Enum):
    TEXTBOX = "textbox"
    SELECT = "select"
    SIZE = "size"
    LABEL = "label"
    STOP = "stop"
    DATEPICKER = "datepicker"
    TIMEPICKER = "timepicker"


class IssueListFieldAllow(str, Enum):
    NUMBERS = "numbers"
    DECIMALS = "decimals"
    ALL = "all"


class LocationStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"


class LocationTypeLabel(str, Enum):
    LOCATION = "Location"
    WAREHOUSE = "Warehouse"
    SUPPLY_HOUSE = "Supply House"
    TRUCK = "Truck"


class SearchFilterType(str, Enum):
    STORE_ID = "StoreId"
    REGION = "Region"
    DISTRICT = "District"
    STATE = "State"
    COUNTRY = "Country"
    COUNTY = "County"
    CITY = "City"


class MliLevelRuleStatus(str, Enum):
    APPROVE = "Approve"
    REJECT = "Reject"
    RETURN = "Return"
    ESCALATE = "Escalate"
    MORE_INFO = "MoreInfo"
    NONE = "None"
    ON_HOLD = "OnHold"


class MlpRuleSetAction(str, Enum):
    APPROVE = "Approve"
    REJECT = "Reject"
    RETURN = "Return"
    ESCALATE = "Escalate"
    MORE_INFO = "MoreInfo"
    ON_HOLD = "OnHold"


class MlpRuleSetWoType(str, Enum):
    """Type of Work Order for MLP Rule Sets."""

    ORIGIN = "Origin"
    NEW = "New"
    EXISTING = "Existing"


class ProposalStatusFilter(str, Enum):
    ALL = "All"
    OPEN = "Open"
    ON_HOLD = "OnHold"
    REVIEWED = "Reviewed"
    APPROVED_NOT_SCHEDULED = "ApprovedNotScheduled"
    APPROVED_SCHEDULED = "ApprovedScheduled"
    REJECTED = "Rejected"
    PENDING_EXT = "PendingExt"  # Pending External


class ProposalSortField(str, Enum):
    LOC_DATE = "LocDate"
    PROPOSAL_NUMBER = "ProposalNumber"
    TRADE = "Trade"
    STORE_ID = "StoreId"
    PROVIDER_NAME = "ProviderName"
    STATUS = "Status"
    SUBSCRIBER_NAME = "SubscriberName"
    CUSTOM_SORT = "CustomSort"


class ProposalActionSource(str, Enum):
    STANDARD = "Standard"
    DECISION_ENGINE = "DecisionEngine"


class SiteAuditStatus(str, Enum):
    UNDEFINED = "Undefined"
    OPEN = "Open"
    COMPLETED = "Completed"


class SiteAuditRatingSystem(str, Enum):
    PASS_FAIL = "PassFail"
    NUMERIC = "Numeric"
    WEIGHTED = "Weighted"
    PERCENTAGE = "Percentage"


class SiteAuditQuantityType(str, Enum):
    DOLLAR = "Dollar"
    QUANTITY = "Quantity"


class PushNotificationType(str, Enum):
    CHECK_IN = "CheckIn"
    CHECK_OUT = "CheckOut"
    BADGE_SCAN_REQUIRED = "BadgeScanRequired"


class PushDeviceType(str, Enum):
    ANDROID = "Android"
    IOS = "iOS"
    AMAZON = "Amazon"


class PushApplication(str, Enum):
    SC_MOBILE = "ScMobile"
    # Add other applications if needed


class EtaTimeUnits(str, Enum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"


# Enums based on "Byte" (string representations of numbers) Literals


class SkillLevelByte(str, Enum):
    """Represents skill level, stored as stringified numbers."""

    SUPERVISOR = "1"
    TECHNICIAN = "2"
    HELPER = "3"


class LaborTypeByte(str, Enum):
    """Represents labor type, stored as stringified numbers."""

    REGULAR = "1"
    OVERTIME = "2"
    DOUBLE_TIME = "3"


class MaterialUnitTypeByte(str, Enum):
    """Represents material unit type, stored as stringified numbers."""

    # TODO: Confirm mapping based on actual API documentation
    EACH = "1"
    BOX = "2"
    FEET = "3"
    TYPE_4 = "4"  # Placeholder
    TYPE_5 = "5"  # Placeholder
    TYPE_6 = "6"  # Placeholder
    TYPE_7 = "7"  # Placeholder
