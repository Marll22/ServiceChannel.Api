from __future__ import annotations

from typing import List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import AssetStatusType, AssetUpdatesStatusType, DateTime, Double, Int32


class AssetAttributesMap(BaseServiceChannelModel):
    """Maps for asset attribute visibility and editability."""

    standard_attributes_map: Optional[Int32] = Field(
        None, alias="StandardAttributesMap"
    )
    viewable_for_providers_attributes_map: Optional[Int32] = Field(
        None, alias="ViewableForProvidersAttributesMap"
    )
    editable_for_providers_attributes_map: Optional[Int32] = Field(
        None, alias="EditableForProvidersAttributesMap"
    )
    required_standard_attributes_map: Optional[Int32] = Field(
        None, alias="RequiredStandardAttributesMap"
    )


class AssetResponse(BaseServiceChannelModel):
    """Represents an Asset."""

    id: Optional[Int32] = Field(
        None,
        alias="Id",
        description="Unique numeric asset identifier assigned by the system.",
    )
    tag: Optional[str] = Field(
        None,
        alias="Tag",
        description="Alphanumeric asset identifier assigned by the client.",
    )
    manufacturer: Optional[str] = Field(
        None, alias="Manufacturer", description="Company name that produces an asset."
    )
    model_no: Optional[str] = Field(
        None, alias="ModelNo", description="Asset model number."
    )
    serial_no: Optional[str] = Field(
        None, alias="SerialNo", description="Asset serial number."
    )
    location_id: Optional[Int32] = Field(
        None,
        alias="LocationId",
        description="Unique numeric identifier of a location an asset is assigned to.",
    )
    area: Optional[str] = Field(
        None, alias="Area", description="Place where an asset is physically located."
    )
    work_order_area: Optional[str] = Field(
        None,
        alias="WorkOrderArea",
        description="Work order area, such as *Dining Room*, *Kitchen*, *Storage*.",
    )
    store_id: Optional[str] = Field(
        None,
        alias="StoreId",
        description="Alphanumeric location identifier assigned by the client.",
    )
    trade: Optional[str] = Field(
        None,
        alias="Trade",
        description="Trade of an asset type the asset is assigned to, for example, *HVAC*, *DOORS*, *ELECTRICAL*.",
    )
    trade_id: Optional[Int32] = Field(
        None,
        alias="TradeId",
        description="Numeric identifier of the primary trade of an asset.",
    )
    type: Optional[str] = Field(
        None,
        alias="Type",
        description="Asset type, for example, *Refrigerator*, *Computer Monitor*, etc.",
    )
    asset_type_id: Optional[Int32] = Field(
        None,
        alias="AssetTypeId",
        description="Unique numeric identifier of an asset type.",
    )
    brand_id: Optional[Int32] = Field(
        None,
        alias="BrandId",
        description="Unique numeric identifier of a manufacturer that produces an asset.",
    )
    install_date: Optional[str] = Field(
        None,
        alias="InstallDate",
        description="Date and time when an asset was installed at the current location.",
    )  # Consider parsing to datetime if format is consistent
    manufacturer_date: Optional[DateTime] = Field(
        None,
        alias="ManufacturerDate",
        description="Date and time when an asset was produced.",
    )
    manufacturer_date_str: Optional[str] = Field(
        None,
        alias="ManufacturerDateStr",
        description="Date and time when an asset was produced by the manufacturer.",
    )
    purchase_date: Optional[str] = Field(
        None,
        alias="PurchaseDate",
        description="Date and time when an asset was purchased.",
    )  # Consider parsing to datetime
    uses_refrigerant: Optional[Int32] = Field(
        None,
        alias="UsesRefrigerant",
        description="Defines whether an asset uses a refrigerant. Possible values: 0 - no, 1 - yes.",
    )
    active: Optional[bool] = Field(
        False,
        alias="Active",
        description="Shows whether an asset is still in use. Possible values: true, false.",
    )
    is_leased: Optional[bool] = Field(
        False,
        alias="IsLeased",
        description="Defines whether an asset is leased. Possible values: true, false.",
    )
    life_expectancy: Optional[Int32] = Field(
        None,
        alias="LifeExpectancy",
        description="Estimated useful life of an asset in months.",
    )
    original_value: Optional[Double] = Field(
        None, alias="OriginalValue", description="Original asset price."
    )
    lease_date: Optional[str] = Field(
        None, alias="LeaseDate", description="Date and time when a lease was signed."
    )  # Consider parsing to datetime
    lease_period: Optional[Int32] = Field(
        None,
        alias="LeasePeriod",
        description="Period of time in months a contracted lease is in place.",
    )
    condition: Optional[Int32] = Field(
        None,
        alias="Condition",
        description="Value representation of an asset condition. Possible values: 0 - broken, 25 - poor, 50 - average, 75 - good, 100 - excellent.",
    )
    condition_string: Optional[str] = Field(
        None,
        alias="ConditionString",
        description="Current condition of an asset. Possible values: broken, poor, average, good, excellent.",
    )
    energy_efficiency: Optional[str] = Field(
        None,
        alias="EnergyEfficiency",
        description="Provides information on energy efficiency of a particular asset. Maximum is 150 characters.",
    )
    capacity: Optional[str] = Field(
        None,
        alias="Capacity",
        description="Provides information on the maximum amount of the refrigerant an asset can contain. Maximum is 150 characters.",
    )
    has_leak_detector: Optional[bool] = Field(
        False,
        alias="HasLeakDetector",
        description="Defines whether an asset has a leak detector and belongs to the Leak Detector asset type. Possible values: true, false.",
    )
    asset_leak_detector_connection_id: Optional[Int32] = Field(
        None,
        alias="AssetLeakDetectorConnectionId",
        description="ID of the leak detector that is connected to an asset.",
    )
    location: Optional[str] = Field(
        None,
        alias="Location",
        description="Place where an asset is physically located.",
        exclude=True,
    )  # Exclude readOnly? API might send it, but we might not need it.
    # warranty: Optional[Warranty] = Field(None, alias='Warranty', description="Object containing warranty parameters.") # Definition Missing
    is_replace_equipment: Optional[bool] = Field(
        False,
        alias="IsReplaceEquipment",
        description="Defines if the current asset is a replacement for another on condition that a tracking number is provided. Possible values: true, false.",
    )
    has_tagged: Optional[bool] = Field(
        False,
        alias="HasTagged",
        description="Defines if an asset contains 'Asset Tag'.",
    )
    last_modified_use_date: Optional[DateTime] = Field(
        None,
        alias="LastModifiedUseDate",
        description="Date and time when an asset was last updated.",
    )
    last_modified_user_name: Optional[str] = Field(
        None,
        alias="LastModifiedUserName",
        description="Name of the user who updated an asset.",
    )
    sub_name: Optional[str] = Field(
        None, alias="SubName", description="Subscriber's name who added an asset."
    )
    # asset_refrigerant: Optional[AssetRefrigerant] = Field(None, alias='AssetRefrigerant') # Definition Missing
    asset_attributes_map: Optional[AssetAttributesMap] = Field(
        None, alias="AssetAttributesMap"
    )
    asset_tag: Optional[str] = Field(
        None,
        alias="AssetTag",
        description="Unique alphanumeric decoded value contained in a barcode, QR code, or NFC tag of an asset.",
    )
    imported_from: Optional[Int32] = Field(
        None,
        alias="ImportedFrom",
        description="Provides the number of the template an asset was imported from.",
    )
    parent_id: Optional[Int32] = Field(
        None,
        alias="ParentId",
        description="Unique numeric identification of an asset that has a circuit or component.",
    )
    description: Optional[str] = Field(
        None,
        alias="Description",
        description="Comment created by a user when adding an asset.",
    )
    has_components: Optional[bool] = Field(
        False,
        alias="HasComponents",
        description="Defines whether an asset has components. Possible values: true, false.",
    )
    has_circuits: Optional[bool] = Field(
        False,
        alias="HasCircuits",
        description="Defines if an asset has an added circuit. Possible values: true, false.",
    )
    is_circuit: Optional[bool] = Field(
        False,
        alias="IsCircuit",
        description="Defines whether an asset is a circuit. Possible values: true, false.",
    )
    subscriber_id: Optional[Int32] = Field(
        None,
        alias="SubscriberId",
        description="Unique numeric ID of the subscriber an asset belongs to.",
    )
    asset_validated: Optional[bool] = Field(
        False,
        alias="AssetValidated",
        description="Defines whether the asset has been validated by a technician. Possible values: true, false.",
    )
    validation_required: Optional[bool] = Field(
        False,
        alias="ValidationRequired",
        description="Defines whether an asset needs to be validated by a technician upon check-in.",
    )
    is_leak_detector: Optional[bool] = Field(
        False,
        alias="IsLeakDetector",
        description="Defines whether an asset belongs to the *Leak Detector* asset type.",
    )
    asset_status: Optional[AssetStatusType] = Field(
        None,
        alias="AssetStatus",
        description="Defines an asset repair status. 0: InUse, 1: OutForRepair, 2: ReplacementRecommended, 3: Repaired, 4: Down, 5: Inactive.",
    )
    asset_updates_status: Optional[AssetUpdatesStatusType] = Field(
        None,
        alias="AssetUpdatesStatus",
        description="Defines the asset update status. 0: Attributes updated by provider, 1: New unconfirmed, 2: Rejected, 3: Asset change confirmed.",
    )
    additional_trades_names: Optional[str] = Field(
        None,
        alias="AdditionalTradesNames",
        description="Names of the additional trades for an asset type.",
    )
    additional_trade_ids: Optional[List[Int32]] = Field(
        None, alias="AdditionalTradeIds"
    )
    created_date: Optional[DateTime] = Field(
        None, alias="CreatedDate", description="Date and time of the asset creation."
    )
    modified_date: Optional[DateTime] = Field(
        None,
        alias="ModifiedDate",
        description="Date and time of the last asset update.",
    )
    asset_type_group_id: Optional[Int32] = Field(
        None, alias="AssetTypeGroupId", description="Unique ID of an asset type group."
    )
    spend: Optional[Double] = Field(
        None,
        alias="Spend",
        description="Total asset cost. Can be calculated if the *IncludeTotalCostOfOwnership* feature flag is enabled.",
    )
    is_carb_reporting: Optional[bool] = Field(
        False,
        alias="IsCarbReporting",
        description="Defines whether an asset is included in a CARB report. Possible values: true, false.",
    )
    asset_validation_status: Optional[Int32] = Field(
        None, alias="AssetValidationStatus"
    )  # Consider using Literal/Enum if values are known
    unable_to_scan_reason: Optional[str] = Field(
        None, alias="UnableToScanReason", description="Asset tag not scanned reason"
    )
    unable_to_scan_reason_custom_text: Optional[str] = Field(
        None,
        alias="UnableToScanReasonCustomText",
        description="Asset tag not scanned reason custom text",
    )
    unable_to_scan_reason_id: Optional[Int32] = Field(
        None,
        alias="UnableToScanReasonId",
        description="Asset tag not scanned reason id",
    )
    # custom_attributes: Optional[List[EquipmentAttributeDescription]] = Field(None, alias='CustomAttributes', description="Custom Attributes") # Definition Missing
    has_childs: Optional[bool] = Field(
        False, alias="HasChilds"
    )  # API uses 'Childs', keeping alias but Python name could be 'has_children' if preferred internally.
    currency: Optional[Int32] = Field(
        None, alias="Currency"
    )  # Assuming this is a currency ID, map to Currency model if definition exists
    modified_date_dto: Optional[DateTime] = Field(
        None, alias="ModifiedDateDto", description="ModifiedDate datetime offset"
    )
    retired_date: Optional[DateTime] = Field(
        None,
        alias="RetiredDate",
        description="Date and time of the asset deactivation.",
    )
