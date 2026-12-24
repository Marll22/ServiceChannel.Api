from __future__ import annotations

from typing import List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .common import Currency
from .types import Int32
from .user import User


class Subscriber(BaseServiceChannelModel):
    """Represents a subscriber (client)."""

    id: Optional[Int32] = Field(None, alias="Id", description="Subscriber ID.")
    name: Optional[str] = Field(None, alias="Name", description="Subscriber name.")
    short_name: Optional[str] = Field(
        None, alias="ShortName", description="Subscriber short name."
    )
    email: Optional[str] = Field(None, alias="Email", description="Subscriber email.")
    users: Optional[List[User]] = Field(None, alias="Users")
    primary_currency: Optional[Currency] = Field(
        None,
        alias="PrimaryCurrency",
        description="Primary currency used by the subscriber.",
    )
    is_outsourced_work_on: bool = Field(
        False,
        alias="IsOutsourcedWorkOn",
        description="Indicates if outsourced work feature is enabled.",
    )


class RegisterSubscriberRequest(BaseServiceChannelModel):
    name: str = Field(..., alias="Name")
    address_1: str = Field(..., alias="Address1")
    address_2: Optional[str] = Field(None, alias="Address2")
    country: str = Field(..., alias="Country")
    state: str = Field(..., alias="State")
    city: str = Field(..., alias="City")
    zip: str = Field(..., alias="Zip")
    email: str = Field(..., alias="Email")
    phone: str = Field(..., alias="Phone")
    fax: Optional[str] = Field(None, alias="Fax")
    contact_name: Optional[str] = Field(None, alias="ContactName")
    tax_id: str = Field(..., alias="TaxId")
    is_personal_tax_id: bool = Field(False, alias="IsPersonalTaxId")
