from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import DateTime, Int32


class Provider(BaseServiceChannelModel):
    """Represents a service provider."""

    id: Optional[Int32] = Field(None, alias="Id", description="Provider ID.")
    name: Optional[str] = Field(
        None, alias="Name", description="Provider company name."
    )
    full_name: Optional[str] = Field(
        None, alias="FullName", description="Full name of the provider contact/company."
    )
    address1: Optional[str] = Field(
        None, alias="Address1", description="Provider address line 1."
    )
    address2: Optional[str] = Field(
        None, alias="Address2", description="Provider address line 2."
    )
    city: Optional[str] = Field(None, alias="City", description="Provider city.")
    state: Optional[str] = Field(None, alias="State", description="Provider state.")
    zip: Optional[str] = Field(None, alias="Zip", description="Provider ZIP code.")
    country: Optional[str] = Field(
        None, alias="Country", description="Provider country."
    )
    main_contact: Optional[str] = Field(
        None,
        alias="MainContact",
        description="Main contact person at the provider company.",
    )
    date_created: Optional[DateTime] = Field(
        None, alias="DateCreated", description="Date the provider record was created."
    )
    email: Optional[str] = Field(
        None, alias="Email", description="Provider email address."
    )
    phone: Optional[str] = Field(
        None, alias="Phone", description="Provider phone number."
    )
    fax_number: Optional[str] = Field(
        None, alias="FaxNumber", description="Provider fax number."
    )
