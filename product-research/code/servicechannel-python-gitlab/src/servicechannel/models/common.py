from typing import Optional

from pydantic import AliasChoices, ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import Double, Int32


class Currency(BaseServiceChannelModel):
    """Represents currency information."""

    id: Optional[Int32] = Field(None, alias="Id", description="Currency ID.")
    alphabetical_code: Optional[str] = Field(
        None,
        alias="AlphabeticalCode",
        description="ISO 4217 currency code (e.g., USD).",
    )
    decimal_count: Optional[Int32] = Field(
        None, alias="DecimalCount", description="Number of decimal places."
    )
    entity: Optional[str] = Field(
        None, alias="Entity", description="Entity associated with the currency."
    )
    currency_name: Optional[str] = Field(
        None,
        alias="CurrencyName",
        description="Name of the currency (e.g., US Dollar).",
    )
    numeric_code: Optional[str] = Field(
        None, alias="NumericCode", description="ISO 4217 numeric code."
    )
    rate: Optional[Double] = Field(
        None, alias="Rate", description="Exchange rate relative to a base currency."
    )


class AdditionalApprovalCodeOption(BaseServiceChannelModel):
    """Option for an additional approval code."""

    id: Optional[Int32] = Field(None, alias="Id", description="Option ID.")
    value: Optional[str] = Field(None, alias="Value", description="Option value text.")


class AdditionalApprovalCode(BaseServiceChannelModel):
    """Represents an additional approval code configuration."""

    value: Optional[str] = Field(
        None, alias="Value", description="Value of the additional approval code."
    )
    # options: Optional[List[AdditionalApprovalCodeOption]] = Field(None, alias='Options', description="List of options for the code.") # Definition Missing
    header: Optional[str] = Field(
        None, alias="Header", description="Header/Name of the additional approval code."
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
    default_value: Optional[str] = Field(
        None,
        alias="DefaultValue",  # Primary alias for serialization if needed
        validation_alias=AliasChoices("DefaultValue", "defaultValue"),
        description="Default value.",
    )


class CountDescriptor(BaseServiceChannelModel):
    """Describes counts (e.g., for Notes, Attachments)."""

    total: Optional[Int32] = Field(None, alias="Total")
    own: Optional[Int32] = Field(None, alias="Own")


class RefrigerantUseReasonCode(BaseServiceChannelModel):
    """Nested details about the reason code for refrigerant usage."""

    id: Optional[Int32] = Field(None, alias="Id")
    order: Optional[Int32] = Field(None, alias="Order")
    purpose: Optional[Int32] = Field(None, alias="Purpose")
    name: Optional[str] = Field(None, alias="Name")
    subscriber_id: Optional[Int32] = Field(None, alias="SubscriberId")
    is_active: bool = Field(False, alias="IsActive")
