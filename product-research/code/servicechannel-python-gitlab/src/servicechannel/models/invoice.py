from __future__ import annotations

from typing import List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .common import AdditionalApprovalCode, Currency
from .types import (
    ApprovalCodeType,
    Byte,
    DateTime,
    Double,
    Float,
    Int32,
    InvoiceStatus,
    LaborTypeByte,
    MaterialUnitTypeByte,
    SkillLevelByte,
)


class InvoiceAdditionalApprovalCode(BaseServiceChannelModel):
    """Represents an additional approval code on an invoice (without options list)."""

    header: Optional[str] = Field(
        None, alias="Header", description="Header/Name of the additional approval code."
    )
    value: Optional[str] = Field(
        None, alias="Value", description="Value of the additional approval code."
    )
    setup_id: Optional[Int32] = Field(
        None, alias="SetupId", description="Setup ID related to the code."
    )
    location_id: Optional[Int32] = Field(
        None, alias="LocationId", description="Location ID related to the code."
    )
    default_option_id: Optional[Int32] = Field(
        None, alias="DefaultOptionId", description="ID of the default option."
    )
    value_format: Optional[Int32] = Field(
        None, alias="ValueFormat", description="Format of the value."
    )
    editable_at_line_item_level: Optional[Int32] = Field(
        None,
        alias="EditableAtLineItemLevel",
        description="Indicates if editable at line item level.",
    )
    # Note: No 'Options' field compared to the standard AdditionalApprovalCode


class InvoiceAmountsDetails(BaseServiceChannelModel):
    """Details of the different charge amounts on an invoice."""

    labor_amount: Optional[Double] = Field(
        None, alias="LaborAmount", description="Amount of the labor charge."
    )
    material_amount: Optional[Double] = Field(
        None, alias="MaterialAmount", description="Amount of the material charge."
    )
    travel_amount: Optional[Double] = Field(
        None, alias="TravelAmount", description="Amount of the trip charge."
    )
    freight_amount: Optional[Double] = Field(
        None, alias="FreightAmount", description="Amount of the freight charge."
    )
    other_amount: Optional[Double] = Field(
        None, alias="OtherAmount", description="Amount of other charges."
    )
    other_description: Optional[str] = Field(
        None,
        alias="OtherDescription",
        description="Description for the 'Other' amount.",
    )


class InvoiceApprovalCodeChild(BaseServiceChannelModel):
    """Represents a specific approval code instance linked to a charge/group."""

    amount: Optional[Double] = Field(
        None,
        alias="Amount",
        description="Amount associated with this specific code split.",
    )
    id: Optional[Int32] = Field(
        None, alias="Id", description="Unique ID of this approval code record."
    )
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice ID."
    )
    invoice_charge_id: Optional[Int32] = Field(
        None,
        alias="InvoiceChargeId",
        description="ID of the associated invoice charge line item.",
    )
    approval_code_type: Optional[ApprovalCodeType] = Field(
        None, alias="ApprovalCodeType", description="Type of the approval code."
    )
    approval_code: Optional[str] = Field(
        None, alias="ApprovalCode", description="The primary approval code value."
    )
    additional_approval_code: Optional[str] = Field(
        None,
        alias="AdditionalApprovalCode",
        description="The secondary/additional approval code value.",
    )
    parent_id: Optional[Int32] = Field(
        None,
        alias="ParentId",
        description="Parent ID within the approval code structure.",
    )
    internal_id: Optional[Int32] = Field(
        None, alias="InternalId", description="Internal identifier."
    )
    internal_parent_id: Optional[Int32] = Field(
        None, alias="InternalParentId", description="Internal parent identifier."
    )
    is_default: bool = Field(
        False,
        alias="IsDefault",
        description="Indicates if this is the default code for the group.",
    )


class InvoiceApprovalCodeGroup(BaseServiceChannelModel):
    """Groups approval codes for a specific invoice line item or tax type."""

    approval_code_type: Optional[ApprovalCodeType] = Field(
        None, alias="ApprovalCodeType", description="Primary type for the group."
    )
    approval_code: Optional[str] = Field(
        None,
        alias="ApprovalCode",
        description="Default or primary approval code for the group.",
    )
    additional_approval_code: Optional[str] = Field(
        None,
        alias="AdditionalApprovalCode",
        description="Default or primary additional approval code for the group.",
    )
    amount: Optional[Double] = Field(
        None,
        alias="Amount",
        description="Total amount covered by this approval code group.",
    )
    approval_codes: Optional[List[InvoiceApprovalCodeChild]] = Field(
        None,
        alias="ApprovalCodes",
        description="List of specific approval code splits within this group.",
    )


class InvoiceApprovalCodeItem(BaseServiceChannelModel):
    """Represents a top-level approval code associated directly with the invoice."""

    # Note: Structure seems identical to InvoiceApprovalCodeChild, reusing definition might be possible
    # but creating a distinct name for clarity based on API structure.

    id: Optional[Int32] = Field(
        None, alias="Id", description="Unique ID of this approval code record."
    )
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice ID."
    )
    invoice_charge_id: Optional[Int32] = Field(
        None,
        alias="InvoiceChargeId",
        description="ID of the associated invoice charge (may be null for header-level).",
    )
    approval_code_type: Optional[ApprovalCodeType] = Field(
        None, alias="ApprovalCodeType", description="Type of the approval code."
    )
    approval_code: Optional[str] = Field(
        None, alias="ApprovalCode", description="The primary approval code value."
    )
    additional_approval_code: Optional[str] = Field(
        None,
        alias="AdditionalApprovalCode",
        description="The secondary/additional approval code value.",
    )
    parent_id: Optional[Int32] = Field(
        None,
        alias="ParentId",
        description="Parent ID within the approval code structure.",
    )
    internal_id: Optional[Int32] = Field(
        None, alias="InternalId", description="Internal identifier."
    )
    internal_parent_id: Optional[Int32] = Field(
        None, alias="InternalParentId", description="Internal parent identifier."
    )
    is_default: bool = Field(
        False, alias="IsDefault", description="Indicates if this is the default code."
    )


class InvoiceCategory(BaseServiceChannelModel):
    """Category associated with an invoice."""

    id: Optional[Int32] = Field(None, alias="Id", description="Category ID.")
    name: Optional[str] = Field(None, alias="Name", description="Category name.")


class InvoiceLabor(BaseServiceChannelModel):
    """Represents a labor line item on an invoice."""

    id: Optional[Int32] = Field(None, alias="Id")
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice identifier."
    )
    skill_level: Optional[SkillLevelByte] = Field(
        None,
        alias="SkillLevel",
        description="Skill level (1: Supervisor, 2: Technician, 3: Helper).",
    )
    labor_type: Optional[LaborTypeByte] = Field(
        None,
        alias="LaborType",
        description="Pay rate type (1: Regular, 2: Overtime, 3: Double time).",
    )
    num_of_tech: Optional[Byte] = Field(
        None, alias="NumOfTech", description="Number of technicians for this line."
    )  # Kept as Byte (string)
    hourly_rate: Optional[Double] = Field(
        None, alias="HourlyRate", description="Hourly rate charged."
    )
    hours: Optional[Double] = Field(
        None, alias="Hours", description="Number of hours worked."
    )
    amount: Optional[Double] = Field(
        None,
        alias="Amount",
        description="Total amount for this labor line (Rate * Hours * Techs).",
    )
    is_off_shore: bool = Field(
        False,
        alias="IsOffShore",
        description="Indicates if work was performed offshore.",
    )  # Assuming 1/2 maps to False/True? Defaulting to False. API says 1/2, model says bool. Check API behavior.
    service_type: Optional[Byte] = Field(
        None,
        alias="ServiceType",
        description="Type of service performed (numeric code).",
    )  # Kept as Byte (string)
    city_performed: Optional[str] = Field(
        None, alias="CityPerformed", description="City where the service was performed."
    )
    rate_discrepancy_reason: Optional[str] = Field(
        None,
        alias="RateDiscrepancyReason",
        description="Reason if the rate charged differs from the agreed rate.",
    )
    agreed_rate: Optional[Double] = Field(
        None, alias="AgreedRate", description="The rate initially agreed upon."
    )
    approval_code_group: Optional[InvoiceApprovalCodeGroup] = Field(
        None,
        alias="ApprovalCodeGroup",
        description="Associated approval codes for this line item.",
    )
    is_rate_discrepancy: Optional[bool] = Field(
        None,
        alias="IsRateDiscrepancy",
        description="Indicates if there is a rate discrepancy (read-only).",
    )  # ReadOnly
    is_nontaxable_vat_eu: bool = Field(
        False,
        alias="isNontaxableVATEU",
        description="Indicates if this line item is non-taxable under EU VAT rules.",
    )  # Note the camelCase alias needed here


class InvoiceLabel(BaseServiceChannelModel):
    """Represents a label applied to an invoice."""

    label_text: Optional[str] = Field(
        None, alias="LabelText", description="The text content of the label."
    )
    invoice_id: Optional[Int32] = Field(
        None,
        alias="InvoiceId",
        description="The ID of the invoice this label is attached to.",
    )
    label_id: Optional[Int32] = Field(
        None, alias="LabelId", description="The unique ID of the label definition."
    )
    is_active: bool = Field(
        False,
        alias="IsActive",
        description="Indicates if the label association is currently active.",
    )


class InvoiceMaterial(BaseServiceChannelModel):
    """Represents a material line item on an invoice."""

    id: Optional[Int32] = Field(None, alias="Id")
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice identifier."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Name or description of the material."
    )
    part_num: Optional[str] = Field(
        None, alias="PartNum", description="Part, serial, or manufacturer number."
    )
    unit_type: Optional[MaterialUnitTypeByte] = Field(
        None, alias="UnitType", description="Unit of measurement (e.g., 1: Each)."
    )
    unit_price: Optional[Double] = Field(
        None, alias="UnitPrice", description="Price per unit."
    )
    part_name: Optional[str] = Field(
        None, alias="PartName", description="Name of the part."
    )
    mark_up_percent: Optional[Double] = Field(
        None, alias="MarkUpPercent", description="Markup percentage applied."
    )
    agreed_mark_up_percent: Optional[Double] = Field(
        None,
        alias="AgreedMarkUpPercent",
        description="The agreed-upon markup percentage.",
    )
    mark_up_discrepancy_reason: Optional[str] = Field(
        None,
        alias="MarkUpDiscrepancyReason",
        description="Reason for markup discrepancy.",
    )
    agreed_part_price: Optional[Double] = Field(
        None, alias="AgreedPartPrice", description="The agreed-upon price for the part."
    )
    quantity: Optional[Double] = Field(
        None, alias="Quantity", description="Quantity of the material used."
    )
    amount: Optional[Double] = Field(
        None,
        alias="Amount",
        description="Total amount for this material line (Price * Quantity * (1 + Markup)).",
    )
    approval_code_group: Optional[InvoiceApprovalCodeGroup] = Field(
        None,
        alias="ApprovalCodeGroup",
        description="Associated approval codes for this line item.",
    )
    is_mark_up_discrepancy: Optional[bool] = Field(
        None,
        alias="IsMarkUpDiscrepancy",
        description="Indicates if there is a markup discrepancy.",
    )
    is_part_price_discrepancy: Optional[bool] = Field(
        None,
        alias="IsPartPriceDiscrepancy",
        description="Indicates if there is a part price discrepancy.",
    )
    price_discrepancy_reason: Optional[str] = Field(
        None,
        alias="PriceDiscrepancyReason",
        description="Reason for price discrepancy.",
    )
    is_nontaxable_vat_eu: bool = Field(
        False,
        alias="isNontaxableVATEU",
        description="Indicates if this line item is non-taxable under EU VAT rules.",
    )  # Note the camelCase alias needed here


class InvoiceOther(BaseServiceChannelModel):
    """Represents an 'other' charge line item on an invoice."""

    id: Optional[Int32] = Field(None, alias="Id")
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice identifier."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the other charge."
    )
    type: Optional[str] = Field(
        None, alias="Type", description="Type category of the other charge."
    )
    amount: Optional[Double] = Field(
        None, alias="Amount", description="Total amount for this 'other' line item."
    )
    unit_type: Optional[Byte] = Field(
        None, alias="UnitType", description="Unit of measurement, if applicable."
    )  # Kept as Byte (string)
    unit_price: Optional[Double] = Field(
        None, alias="UnitPrice", description="Price per unit, if applicable."
    )
    quantity: Optional[Double] = Field(
        None, alias="Quantity", description="Quantity, if applicable."
    )
    agreed_unit_price: Optional[Double] = Field(
        None, alias="AgreedUnitPrice", description="The agreed-upon unit price."
    )
    unit_price_discrepancy_reason: Optional[str] = Field(
        None,
        alias="UnitPriceDiscrepancyReason",
        description="Reason for unit price discrepancy.",
    )
    price_list_other_charge_id: Optional[Int32] = Field(
        None,
        alias="PriceListOtherChargeId",
        description="ID linking to a predefined 'other charge' in a price list.",
    )
    is_unit_price_discrepancy: Optional[bool] = Field(
        None,
        alias="IsUnitPriceDiscrepancy",
        description="Indicates if there is a unit price discrepancy (read-only).",
    )  # ReadOnly
    approval_code_group: Optional[InvoiceApprovalCodeGroup] = Field(
        None,
        alias="ApprovalCodeGroup",
        description="Associated approval codes for this line item.",
    )
    is_nontaxable_vat_eu: bool = Field(
        False,
        alias="isNontaxableVATEU",
        description="Indicates if this line item is non-taxable under EU VAT rules.",
    )  # Note the camelCase alias needed here


class InvoicePayment(BaseServiceChannelModel):
    """Represents a payment made against an invoice."""

    id: Optional[Int32] = Field(
        None, alias="Id", description="Numeric identifier of the payment record."
    )
    payment_date: Optional[DateTime] = Field(
        None, alias="PaymentDate", description="Date and time the payment was made."
    )
    paid_by: Optional[str] = Field(
        None, alias="PaidBy", description="Username who recorded the payment."
    )
    payment_number: Optional[str] = Field(
        None,
        alias="PaymentNumber",
        description="Payment reference number (e.g., check number).",
    )
    payment_amount: Optional[Double] = Field(
        None, alias="PaymentAmount", description="Amount paid."
    )


class InvoiceTaxesDetails(BaseServiceChannelModel):
    """Details of tax amounts and percentages applied to an invoice."""

    labor_tax_percent: Optional[Double] = Field(
        None, alias="LaborTaxPercent", description="Labor tax rate (percentage)."
    )
    material_tax_percent: Optional[Double] = Field(
        None, alias="MaterialTaxPercent", description="Material tax rate (percentage)."
    )
    travel_tax_percent: Optional[Double] = Field(
        None, alias="TravelTaxPercent", description="Travel tax rate (percentage)."
    )
    freight_tax_percent: Optional[Double] = Field(
        None, alias="FreightTaxPercent", description="Freight tax rate (percentage)."
    )
    other_tax_percent: Optional[Double] = Field(
        None, alias="OtherTaxPercent", description="Other tax rate (percentage)."
    )
    labor_tax: Optional[Double] = Field(
        None, alias="LaborTax", description="Calculated labor tax amount."
    )
    material_tax: Optional[Double] = Field(
        None, alias="MaterialTax", description="Calculated material tax amount."
    )
    travel_tax: Optional[Double] = Field(
        None, alias="TravelTax", description="Calculated travel tax amount."
    )
    freight_tax: Optional[Double] = Field(
        None, alias="FreightTax", description="Calculated freight tax amount."
    )
    other_tax: Optional[Double] = Field(
        None, alias="OtherTax", description="Calculated other tax amount."
    )


class InvoiceTravel(BaseServiceChannelModel):
    """Represents a travel/trip charge line item on an invoice."""

    id: Optional[Int32] = Field(None, alias="Id")
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Parent Invoice identifier."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the travel charge."
    )
    unit_type: Optional[Byte] = Field(
        None,
        alias="UnitType",
        description="Unit of measurement (e.g., miles, km, flat rate).",
    )  # Kept as Byte (string)
    unit_price: Optional[Double] = Field(
        None, alias="UnitPrice", description="Price per unit."
    )
    quantity: Optional[Double] = Field(
        None, alias="Quantity", description="Quantity (e.g., number of miles)."
    )
    amount: Optional[Double] = Field(
        None, alias="Amount", description="Total amount for this travel line."
    )
    is_off_shore: bool = Field(
        False, alias="IsOffShore", description="Indicates if related to offshore work."
    )  # See comment on InvoiceLabor.is_off_shore
    approval_code_group: Optional[InvoiceApprovalCodeGroup] = Field(
        None,
        alias="ApprovalCodeGroup",
        description="Associated approval codes for this line item.",
    )
    is_nontaxable_vat_eu: bool = Field(
        False,
        alias="isNontaxableVATEU",
        description="Indicates if this line item is non-taxable under EU VAT rules.",
    )  # Note the camelCase alias needed here


class InvoiceVendorPayee(BaseServiceChannelModel):
    """Vendor payee information associated with an invoice."""

    id: Optional[Int32] = Field(None, alias="Id", description="Payee ID.")
    vendor_number: Optional[str] = Field(
        None, alias="VendorNumber", description="Vendor number."
    )
    full_name: Optional[str] = Field(
        None, alias="FullName", description="Payee full name."
    )
    address1: Optional[str] = Field(
        None, alias="Address1", description="Address line 1."
    )
    address2: Optional[str] = Field(
        None, alias="Address2", description="Address line 2."
    )
    city: Optional[str] = Field(None, alias="City", description="City.")
    state: Optional[str] = Field(None, alias="State", description="State/Province.")
    zip: Optional[str] = Field(None, alias="Zip", description="ZIP/Postal code.")
    country: Optional[str] = Field(None, alias="Country", description="Country code.")


class InvoiceWeatherEvent(BaseServiceChannelModel):
    """Weather event information linked to an invoice."""

    id: Optional[Int32] = Field(None, alias="Id", description="Weather event ID.")
    name: Optional[str] = Field(
        None, alias="Name", description="Name of the weather event."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the event."
    )
    invoice_id: Optional[Int32] = Field(
        None, alias="InvoiceId", description="Associated Invoice ID."
    )


class StatusHistoryShortItem(BaseServiceChannelModel):
    """A brief entry in the invoice status history."""

    created_by: Optional[str] = Field(
        None, alias="CreatedBy", description="Username who performed the action."
    )
    created_by_id: Optional[Int32] = Field(
        None, alias="CreatedById", description="User ID who performed the action."
    )
    status: Optional[InvoiceStatus] = Field(
        None, alias="Status", description="The status set by this action."
    )  # Using Literal
    inv_id: Optional[Int32] = Field(None, alias="InvId", description="Invoice ID.")
    action_date: Optional[str] = Field(
        None, alias="ActionDate", description="Timestamp of the action (string format)."
    )  # Kept as string, consider parsing if format is consistent ISO


class Tax2Details(BaseServiceChannelModel):
    """Details for secondary tax (e.g., GST/PST in Canada)."""

    tax2_amount: Optional[Double] = Field(
        None, alias="Tax2Amount", description="Amount of the secondary tax."
    )
    tax2_name: Optional[str] = Field(
        None,
        alias="Tax2Name",
        description="Name of the secondary tax (e.g., 'GST', 'PST', 'VAT').",
    )


class Invoice(BaseServiceChannelModel):
    """
    Represents detailed information about a single invoice.
    Returned by GET /invoices/{invoiceId}
    """

    # --- Core Invoice Identifiers ---
    id: Optional[Int32] = Field(
        None, alias="Id", description="Unique numeric identifier for the invoice."
    )
    number: Optional[str] = Field(
        None,
        alias="Number",
        description="Invoice number assigned by the system or provider.",
    )  # API doc says 'Gets or sets', Example uses 'Number'
    invoice_number: Optional[str] = Field(
        None,
        alias="InvoiceNumber",
        description="Invoice number (potentially redundant with 'Number').",
    )  # API doc has this separately?
    provider_id: Optional[Int32] = Field(
        None,
        alias="ProviderId",
        description="Identifier of the provider who submitted the invoice.",
    )
    subscriber_id: Optional[Int32] = Field(
        None,
        alias="SubscriberId",
        description="Identifier of the subscriber (client) the invoice is for.",
    )
    location_id: Optional[Int32] = Field(
        None, alias="LocationId", description="Identifier of the location serviced."
    )
    wo_tracking_number: Optional[Int32] = Field(
        None,
        alias="WoTrackingNumber",
        description="Associated Work Order tracking number.",
    )
    project_id: Optional[Int32] = Field(
        None, alias="ProjectId", description="Associated Project ID, if any."
    )
    batch_number: Optional[str] = Field(
        None, alias="BatchNumber", description="Batch number if processed in a batch."
    )

    # --- Status and Dates ---
    status: Optional[InvoiceStatus] = Field(
        None, alias="Status", description="Current status of the invoice."
    )  # Using Literal
    status_change_date: Optional[DateTime] = Field(
        None,
        alias="StatusChangeDate",
        description="Timestamp of the last status change.",
    )
    status_change_user: Optional[str] = Field(
        None,
        alias="StatusChangeUser",
        description="Username who last changed the status.",
    )
    status_change_userid: Optional[str] = Field(
        None,
        alias="StatusChangeUserid",
        description="User ID who last changed the status.",
    )  # String in example
    last_action_date: Optional[DateTime] = Field(
        None,
        alias="LastActionDate",
        description="Timestamp of the last action taken on the invoice.",
    )
    posted_date: Optional[DateTime] = Field(
        None, alias="PostedDate", description="Date and time the invoice was posted."
    )
    invoice_date: Optional[DateTime] = Field(
        None, alias="InvoiceDate", description="Date specified on the invoice document."
    )
    paid_date: Optional[DateTime] = Field(
        None, alias="PaidDate", description="Date the invoice was paid."
    )
    approved_date: Optional[DateTime] = Field(
        None, alias="ApprovedDate", description="Date the invoice was approved."
    )
    starred_date: Optional[DateTime] = Field(
        None, alias="StarredDate", description="Date the invoice was starred/flagged."
    )
    transferred_date: Optional[DateTime] = Field(
        None,
        alias="TransferredDate",
        description="Date the invoice was transferred (e.g., to AP system).",
    )
    updated_date: Optional[DateTime] = Field(
        None,
        alias="UpdatedDate",
        description="Timestamp of the last update to the invoice record.",
    )
    # String Date Fields (Potentially redundant, included for completeness based on API response)
    posted_date_str: Optional[str] = Field(
        None, alias="PostedDateStr", description="Posted date as string (read-only)."
    )
    invoice_date_str: Optional[str] = Field(
        None, alias="InvoiceDateStr", description="Invoice date as string (read-only)."
    )
    paid_date_str: Optional[str] = Field(
        None, alias="PaidDateStr", description="Paid date as string (read-only)."
    )
    starred_date_str: Optional[str] = Field(
        None, alias="StarredDateStr", description="Starred date as string (read-only)."
    )
    approved_date_str: Optional[str] = Field(
        None,
        alias="ApprovedDateStr",
        description="Approved date as string (read-only).",
    )
    transferred_date_str: Optional[str] = Field(
        None,
        alias="TransferredDateStr",
        description="Transferred date as string (read-only).",
    )
    last_action_date_str: Optional[str] = Field(
        None,
        alias="LastActionDateStr",
        description="Last action date as string (read-only).",
    )
    status_change_date_str: Optional[str] = Field(
        None,
        alias="StatusChangeDateStr",
        description="Status change date as string (read-only).",
    )

    # --- Financial Amounts and Currency ---
    invoice_total: Optional[Double] = Field(
        None,
        alias="InvoiceTotal",
        description="Total amount of the invoice including taxes.",
    )
    invoice_balance: Optional[Double] = Field(
        None,
        alias="InvoiceBalance",
        description="Remaining balance due on the invoice.",
    )
    subtotal: Optional[Double] = Field(
        None, alias="Subtotal", description="Invoice subtotal before taxes."
    )
    invoice_tax: Optional[Double] = Field(
        None, alias="InvoiceTax", description="Total primary tax amount."
    )
    posted_tax_rate: Optional[Float] = Field(
        None,
        alias="PostedTaxRate",
        description="Primary tax rate at the time of posting.",
    )
    posted_tax2_rate: Optional[Float] = Field(
        None,
        alias="PostedTax2Rate",
        description="Secondary tax rate at the time of posting.",
    )
    discount: Optional[Double] = Field(
        None, alias="Discount", description="Discount amount applied."
    )
    discount_percent: Optional[Double] = Field(
        None, alias="DiscountPercent", description="Discount percentage."
    )
    subscriber_fee: Optional[Double] = Field(
        None, alias="SubscriberFee", description="Fees charged to the subscriber."
    )
    provider_fee: Optional[Double] = Field(
        None, alias="ProviderFee", description="Fees charged to the provider."
    )
    early_pay_fee_percent: Optional[Double] = Field(
        None,
        alias="EarlyPayFeePercent",
        description="Fee percentage for early payment.",
    )
    currency: Optional[Currency] = Field(
        None, alias="Currency", description="Currency details for the invoice amounts."
    )
    non_taxable_labor: Optional[Int32] = Field(
        None,
        alias="NonTaxableLabor",
        description="Non-taxable portion of labor amount.",
    )  # Type seems odd (Int32?), expecting Double
    non_taxable_travel: Optional[Int32] = Field(
        None,
        alias="NonTaxableTravel",
        description="Non-taxable portion of travel amount.",
    )  # Type seems odd (Int32?), expecting Double
    non_taxable_material: Optional[Int32] = Field(
        None,
        alias="NonTaxableMaterial",
        description="Non-taxable portion of material amount.",
    )  # Type seems odd (Int32?), expecting Double
    non_taxable_freight: Optional[Int32] = Field(
        None,
        alias="NonTaxableFreight",
        description="Non-taxable portion of freight amount.",
    )  # Type seems odd (Int32?), expecting Double
    non_taxable_other: Optional[Int32] = Field(
        None,
        alias="NonTaxableOther",
        description="Non-taxable portion of other amount.",
    )  # Type seems odd (Int32?), expecting Double

    # --- Invoice Details and Line Items ---
    description: Optional[str] = Field(
        None,
        alias="Description",
        description="Overall description or summary for the invoice.",
    )
    trade: Optional[str] = Field(
        None,
        alias="Trade",
        description="Primary trade associated with the invoice/work order.",
    )
    category: Optional[InvoiceCategory] = Field(
        None, alias="Category", description="Invoice category."
    )
    comments: Optional[str] = Field(
        None, alias="Comments", description="General comments on the invoice."
    )
    terms: Optional[str] = Field(None, alias="Terms", description="Payment terms.")
    invoice_amounts_details: Optional[InvoiceAmountsDetails] = Field(
        None,
        alias="InvoiceAmountsDetails",
        description="Breakdown of amounts by charge type.",
    )
    invoice_taxes_details: Optional[InvoiceTaxesDetails] = Field(
        None,
        alias="InvoiceTaxesDetails",
        description="Breakdown of taxes by charge type.",
    )
    tax2_details: Optional[Tax2Details] = Field(
        None,
        alias="Tax2Details",
        description="Details of the secondary tax, if applicable.",
    )
    labors: Optional[List[InvoiceLabor]] = Field(
        None, alias="Labors", description="List of labor line items."
    )
    materials: Optional[List[InvoiceMaterial]] = Field(
        None, alias="Materials", description="List of material line items."
    )
    travels: Optional[List[InvoiceTravel]] = Field(
        None, alias="Travels", description="List of travel/trip charge line items."
    )
    others: Optional[List[InvoiceOther]] = Field(
        None, alias="Others", description="List of other charge line items."
    )

    # --- Approval Codes ---
    approval_code: Optional[str] = Field(
        None,
        alias="ApprovalCode",
        description="Primary approval code for the invoice header.",
    )
    additional_approval_codes: Optional[List[InvoiceAdditionalApprovalCode]] = Field(
        None,
        alias="AdditionalApprovalCodes",
        description="List of additional approval codes applied at the header level.",
    )
    editable_additional_approval_code: Optional[AdditionalApprovalCode] = Field(
        None,
        alias="EditableAdditionalApprovalCode",
        description="Editable additional approval code details (includes options).",
    )  # Reusing existing model
    tax_approval_code_groups: Optional[List[InvoiceApprovalCodeGroup]] = Field(
        None,
        alias="TaxApprovalCodeGroups",
        description="Approval code groups specifically for the primary tax.",
    )
    tax2_approval_code_groups: Optional[List[InvoiceApprovalCodeGroup]] = Field(
        None,
        alias="Tax2ApprovalCodeGroups",
        description="Approval code groups specifically for the secondary tax.",
    )
    freight_approval_code_groups: Optional[List[InvoiceApprovalCodeGroup]] = Field(
        None,
        alias="FreightApprovalCodeGroups",
        description="Approval code groups specifically for freight charges.",
    )
    approval_codes: Optional[List[InvoiceApprovalCodeItem]] = Field(
        None,
        alias="ApprovalCodes",
        description="List of all detailed approval code assignments for the invoice.",
    )
    is_charges_approval_codes_default: bool = Field(
        False,
        alias="IsChargesApprovalCodesDefault",
        description="Indicates if line item approval codes default to header codes.",
    )

    # --- Vendor and Payee ---
    vendor_payee: Optional[InvoiceVendorPayee] = Field(
        None, alias="VendorPayee", description="Details of the vendor payee."
    )
    vendor_payee_id: Optional[Int32] = Field(
        None,
        alias="VendorPayeeId",
        description="Identifier for the vendor payee record.",
    )
    provider_name: Optional[str] = Field(
        None, alias="ProviderName", description="Name of the provider."
    )  # Often same as VendorPayee.FullName

    # --- Flags and Metadata ---
    with_auto_approval_criteria: bool = Field(
        False,
        alias="WithAutoApprovalCriteria",
        description="Indicates if the invoice met auto-approval criteria.",
    )
    in_payment_manager: bool = Field(
        False,
        alias="InPaymentManager",
        description="Indicates if the invoice is managed via Payment Manager.",
    )
    is_hide_username_on_invoice: bool = Field(
        False,
        alias="IsHideUsernameOnInvoice",
        description="Flag to hide username on invoice outputs.",
    )
    is_invoice_negative_line_items_enabled: bool = Field(
        False,
        alias="IsInvoiceNegativeLineItemsEnabled",
        description="Flag indicating if negative line items are allowed.",
    )
    is_holiday_labor_rate: bool = Field(
        False,
        alias="IsHolidayLaborRate",
        description="Flag indicating if holiday labor rates were used.",
    )
    is_restricted_for_changes: bool = Field(
        False,
        alias="IsRestrictedForChanges",
        description="Indicates if the invoice is currently locked from changes.",
    )
    with_mismatched_rates: bool = Field(
        False,
        alias="WithMismatchedRates",
        description="Indicates if any line items have rate discrepancies.",
    )
    is_outsourced: bool = Field(
        False, alias="IsOutsourced", description="Indicates if the work was outsourced."
    )
    is_starred: bool = Field(
        False,
        alias="IsStarred",
        description="Indicates if the invoice is flagged/starred.",
    )
    starred_by: Optional[str] = Field(
        None, alias="StarredBy", description="Username who starred the invoice."
    )
    is_transferred: Optional[bool] = Field(
        None,
        alias="IsTransferred",
        description="Indicates if the invoice has been transferred (read-only).",
    )  # ReadOnly
    labor_tax_included: bool = Field(
        False,
        alias="LaborTaxIncluded",
        description="Indicates if tax is included in the labor line amounts.",
    )
    travel_tax_included: bool = Field(
        False,
        alias="TravelTaxIncluded",
        description="Indicates if tax is included in the travel line amounts.",
    )
    materials_tax_included: bool = Field(
        False,
        alias="MaterialsTaxIncluded",
        description="Indicates if tax is included in the material line amounts.",
    )
    freight_tax_included: bool = Field(
        False,
        alias="FreightTaxIncluded",
        description="Indicates if tax is included in the freight line amounts.",
    )
    other_tax_included: bool = Field(
        False,
        alias="OtherTaxIncluded",
        description="Indicates if tax is included in the other line amounts.",
    )
    is_exists: Optional[bool] = Field(
        None,
        alias="IsExists",
        description="Indicates if the invoice exists (read-only, likely always true here).",
    )  # ReadOnly
    is_duplicate: bool = Field(
        False,
        alias="IsDuplicate",
        description="Flag indicating if this invoice is marked as a duplicate.",
    )
    stored_features: Optional[List[str]] = Field(
        None,
        alias="StoredFeatures",
        description="List of feature flags or settings active for this invoice.",
    )
    previous_updated: Optional[str] = Field(
        None,
        alias="PreviousUpdated",
        description="Timestamp or indicator of previous update state.",
    )  # Type unclear, using string

    # --- Related Objects ---
    payments: Optional[List[InvoicePayment]] = Field(
        None,
        alias="Payments",
        description="List of payments made against this invoice.",
    )
    labels: Optional[List[InvoiceLabel]] = Field(
        None, alias="Labels", description="List of labels applied to this invoice."
    )
    weather_event_type_for_invoice: Optional[InvoiceWeatherEvent] = Field(
        None,
        alias="WeatherEventTypeForInvoice",
        description="Associated weather event information.",
    )
    status_history_short: Optional[List[StatusHistoryShortItem]] = Field(
        None, alias="StatusHistoryShort", description="Short summary of status history."
    )
    wo_assigned_to: Optional[str] = Field(
        None,
        alias="WoAssignedTo",
        description="Username the related WO was assigned to.",
    )

    # --- Dispute/Rejection ---
    dispute_reason: Optional[str] = Field(
        None,
        alias="DisputeReason",
        description="Reason provided if the invoice is disputed.",
    )
    rejection_reason_description: Optional[str] = Field(
        None,
        alias="RejectionReasonDescription",
        description="Reason provided if the invoice was rejected.",
    )

    # --- User/System Info ---
    posted_by: Optional[str] = Field(
        None, alias="PostedBy", description="Username who posted the invoice."
    )


class AddInvoiceAttachmentAction(BaseServiceChannelModel):
    """Represents an attachment to be added during invoice creation."""

    name: Optional[str] = Field(
        None, alias="Name", description="Filename of the attachment."
    )
    description: Optional[str] = Field(
        None, alias="Description", description="Description of the attachment."
    )
    path: Optional[str] = Field(
        None,
        alias="Path",
        description="Path or reference to the attachment content (mechanism depends on API implementation, e.g., pre-uploaded ID or specific format).",
    )
    visibility: Optional[Int32] = Field(
        None,
        alias="Visibility",
        description="Visibility level (e.g., 1: Provider Only, 2: Client Only, 3: Subscriber Only). Null might mean Public/Default.",
    )
    is_invoice_digital_copy: bool = Field(
        False,
        alias="IsInvoiceDigitalCopy",
        description="Mark attachment as an Invoice Digital Copy.",
    )


class CreatingInvoiceTaxIncludedAction(BaseServiceChannelModel):
    """Specifies which charge types have tax included in their amounts for creation."""

    labor_tax_included: Optional[Byte] = Field(
        None,
        alias="LaborTaxIncluded",
        description="Indicates if tax is included in labor amount (byte/string '0' or '1').",
    )
    travel_tax_included: Optional[Byte] = Field(
        None,
        alias="TravelTaxIncluded",
        description="Indicates if tax is included in travel amount (byte/string '0' or '1').",
    )
    material_tax_included: Optional[Byte] = Field(
        None,
        alias="MaterialTaxIncluded",
        description="Indicates if tax is included in material amount (byte/string '0' or '1').",
    )
    freight_tax_included: Optional[Byte] = Field(
        None,
        alias="FreightTaxIncluded",
        description="Indicates if tax is included in freight amount (byte/string '0' or '1').",
    )
    other_tax_included: Optional[Byte] = Field(
        None,
        alias="OtherTaxIncluded",
        description="Indicates if tax is included in other amount (byte/string '0' or '1').",
    )


class CreateInvoiceAction(BaseServiceChannelModel):
    """
    Represents the request body for creating a new invoice via POST /invoices.
    """

    # --- Required Fields ---
    invoice_number: str = Field(
        ...,
        alias="InvoiceNumber",
        description="Invoice identifier provided by the user. Must be unique for the provider.",
    )
    wo_identifier: str = Field(
        ...,
        alias="WoIdentifier",
        description="Work Order identifier (TrackingNumber, WorkOrderNumber, or PurchaseNumber).",
    )

    # --- Optional Header Fields ---
    invoice_date: Optional[DateTime] = Field(
        None,
        alias="InvoiceDate",
        description="Date and time when the invoice was issued.",
    )
    invoice_date_dto: Optional[DateTime] = Field(
        None,
        alias="InvoiceDateDTO",
        description="Date and time when the invoice was issued, including UTC offset.",
    )
    invoice_tax: Optional[Double] = Field(
        None, alias="InvoiceTax", description="The total amount of the primary tax."
    )
    posted_tax_rate: Optional[Float] = Field(
        None,
        alias="PostedTaxRate",
        description="Primary tax rate (used for calculation if tax amount not provided).",
    )  # Seems unusual for creation, but in spec.
    non_taxable_labor: Optional[Int32] = Field(
        None,
        alias="NonTaxableLabor",
        description="Non-taxable portion of labor amount (if applicable).",
    )  # Type Int32 is per spec, though Double might be expected.
    non_taxable_travel: Optional[Int32] = Field(
        None,
        alias="NonTaxableTravel",
        description="Non-taxable portion of travel amount.",
    )
    non_taxable_material: Optional[Int32] = Field(
        None,
        alias="NonTaxableMaterial",
        description="Non-taxable portion of material amount.",
    )
    non_taxable_freight: Optional[Int32] = Field(
        None,
        alias="NonTaxableFreight",
        description="Non-taxable portion of freight amount.",
    )
    non_taxable_other: Optional[Int32] = Field(
        None,
        alias="NonTaxableOther",
        description="Non-taxable portion of other amount.",
    )
    with_mismatched_rates: Optional[bool] = Field(
        False,
        alias="WithMismatchedRates",
        description="Flag if known rate mismatches exist (usually calculated, but settable).",
    )
    invoice_total: Optional[Double] = Field(
        None,
        alias="InvoiceTotal",
        description="Total invoice amount. Often calculated server-side based on line items and taxes, but can be provided.",
    )
    invoice_text: Optional[str] = Field(
        None,
        alias="InvoiceText",
        description="Detailed description of the work completed (may be required by subscriber settings).",
    )
    tax2_details: Optional[Tax2Details] = Field(
        None,
        alias="Tax2Details",
        description="Details for secondary tax (e.g., for Canada).",
    )  # Reusing model
    tax_included: Optional[CreatingInvoiceTaxIncludedAction] = Field(
        None,
        alias="TaxIncluded",
        description="Specifies which line item types include tax in their amounts.",
    )
    explain_dispute: Optional[str] = Field(
        None,
        alias="ExplainDispute",
        description="Explanation if submitting an invoice as disputed (uncommon on creation).",
    )
    submit_disputed: Optional[bool] = Field(
        False,
        alias="SubmitDisputed",
        description="Flag to submit the invoice in a disputed status (uncommon on creation).",
    )
    vendor_id: Optional[Int32] = Field(
        None,
        alias="VendorId",
        description="Vendor Payee identifier (usually derived server-side, but can be specified).",
    )
    terms: Optional[str] = Field(
        None, alias="Terms", description="Invoice payment terms."
    )

    # --- Optional Detail Sections (Line Items) ---
    # Provide these for Line Item Invoicing. Omit for Standard Invoicing (where InvoiceAmountsDetails might be used instead, though typically calculated).
    invoice_amounts_details: Optional[InvoiceAmountsDetails] = Field(
        None,
        alias="InvoiceAmountsDetails",
        description="Breakdown of amounts by charge type (can be used for Standard Invoice or calculated from line items).",
    )  # Reusing model
    invoice_taxes_details: Optional[InvoiceTaxesDetails] = Field(
        None,
        alias="InvoiceTaxesDetails",
        description="Breakdown of taxes by charge type (can be used for Standard Invoice or calculated from line items/rates).",
    )  # Reusing model
    labors: Optional[List[InvoiceLabor]] = Field(
        None, alias="Labors", description="List of labor line items."
    )  # Reusing model
    materials: Optional[List[InvoiceMaterial]] = Field(
        None, alias="Materials", description="List of material line items."
    )  # Reusing model
    travels: Optional[List[InvoiceTravel]] = Field(
        None, alias="Travels", description="List of travel/trip charge line items."
    )  # Reusing model
    others: Optional[List[InvoiceOther]] = Field(
        None, alias="Others", description="List of other charge line items."
    )  # Reusing model

    # --- Optional Attachments ---
    attachments: Optional[List[AddInvoiceAttachmentAction]] = Field(
        None,
        alias="Attachments",
        description="List of attachments to add to the invoice.",
    )
