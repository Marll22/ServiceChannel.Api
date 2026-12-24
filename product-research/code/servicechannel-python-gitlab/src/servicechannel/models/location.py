from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import DateTime, Double, Int32, LocationTypeLabel


class Location(BaseServiceChannelModel):
    """Represents a geographical location or store."""

    store_id: Optional[str] = Field(
        None,
        alias="StoreId",
        description="Alphanumeric identifier of the store in the client's system.",
    )
    id: Optional[Int32] = Field(
        None, alias="Id", description="Unique location identifier."
    )
    subscriber_id: Optional[Int32] = Field(
        None, alias="SubscriberId", description="Unique subscriber identifier."
    )
    short_name: Optional[str] = Field(
        None, alias="ShortName", description="Shortened location name."
    )
    full_name: Optional[str] = Field(
        None, alias="FullName", description="Full name of the location."
    )
    name: Optional[str] = Field(
        None, alias="Name", description="Location name."
    )  # May alias FullName depending on API behavior
    address1: Optional[str] = Field(
        None, alias="Address1", description="Additional location address."
    )
    address2: Optional[str] = Field(
        None, alias="Address2", description="Main location address."
    )
    region: Optional[str] = Field(
        None,
        alias="Region",
        description="Part of the country where the location is situated.",
    )
    district: Optional[str] = Field(
        None,
        alias="District",
        description="Abbreviation of the town or country area where the location is situated.",
    )
    city: Optional[str] = Field(None, alias="City", description="Location city.")
    state: Optional[str] = Field(
        None, alias="State", description="State where the location is situated."
    )
    country: Optional[str] = Field(
        None,
        alias="Country",
        description="Abbreviation of the country name where the location is situated.",
    )
    store_open: Optional[DateTime] = Field(
        None, alias="StoreOpen", description="Opening time."
    )
    store_close: Optional[DateTime] = Field(
        None, alias="StoreClose", description="Closing time."
    )
    zip: Optional[str] = Field(
        None, alias="Zip", description="Location ZIP or postal code."
    )
    main_contact: Optional[str] = Field(
        None,
        alias="MainContact",
        description="Name of the main person to contact at the location.",
    )
    phone_number: Optional[str] = Field(
        None, alias="PhoneNumber", description="Contact phone number of the location."
    )
    fax_number: Optional[str] = Field(
        None,
        alias="FaxNumber",
        description="Fax number the location can be contacted at.",
    )
    facility_manager: Optional[str] = Field(
        None, alias="FacilityManager", description="Name of the facility manager."
    )
    email: Optional[str] = Field(
        None, alias="Email", description="Email the location can be contacted at."
    )
    notes_count: Optional[Int32] = Field(
        None,
        alias="NotesCount",
        description="Number of notes associated with the location.",
    )
    location_type_id: Optional[Int32] = Field(
        None,
        alias="LocationTypeId",
        description="Numeric identifier of the location type.",
    )
    location_type: Optional[str] = Field(
        None, alias="LocationType", description="Name of the location type."
    )
    latitude: Optional[Double] = Field(
        None, alias="Latitude", description="Global position. Latitude."
    )
    longitude: Optional[Double] = Field(
        None, alias="Longitude", description="Global position. Longitude."
    )
    time_zone_id: Optional[str] = Field(
        None,
        alias="TimeZoneId",
        description="Timezone ID string (e.g., 'America/New_York').",
    )
    time_zone_info_id: Optional[Int32] = Field(
        None,
        alias="TimeZoneInfoId",
        description="Numeric identifier of the location time zone.",
    )
    time_shift_to_est: Optional[Int32] = Field(
        None, alias="TimeShiftToEst", description="Time shift relative to EST."
    )  # Consider removing if TimeZoneId is reliable
    retired_all_providers_date: Optional[DateTime] = Field(
        None,
        alias="RetiredAllProvidersDate",
        description="Date when all providers were retired for this location.",
    )
    retired_login: Optional[str] = Field(
        None,
        alias="RetiredLogin",
        description="Login of the user who retired all providers.",
    )
    updated_user_name: Optional[str] = Field(
        None,
        alias="UpdatedUserName",
        description="Username of the last user who updated the location.",
    )
    updated_date: Optional[DateTime] = Field(
        None, alias="UpdatedDate", description="Date the location was last updated."
    )
    updated_location_notes_user_name: Optional[str] = Field(
        None,
        alias="UpdatedLocationNotesUserName",
        description="Username of the last user who updated location notes.",
    )
    updated_location_notes_date: Optional[DateTime] = Field(
        None,
        alias="UpdatedLocationNotesDate",
        description="Date the location notes were last updated.",
    )
    square_value: Optional[Double] = Field(
        None, alias="SquareValue", description="Square footage/meterage."
    )
    square_measure: Optional[str] = Field(
        None,
        alias="SquareMeasure",
        description="Unit for square value (e.g., 'ft', 'm').",
    )
    time_zone_short_description: Optional[str] = Field(
        None,
        alias="TimeZoneShortDescription",
        description="Abbreviated timezone name (e.g., EST).",
    )
    time_zone_ms_name: Optional[str] = Field(
        None, alias="TimeZoneMsName", description="Microsoft timezone name."
    )
    time_zone_iana_name: Optional[str] = Field(
        None, alias="TimeZoneIanaName", description="IANA timezone name."
    )
    type_label: Optional[LocationTypeLabel] = Field(
        None, alias="TypeLabel", description="Type label (Location, Warehouse, etc.)."
    )
    supplier: Optional[str] = Field(
        None, alias="Supplier", description="Supplier name if applicable."
    )
    county_id: Optional[Int32] = Field(None, alias="CountyId", description="County ID.")
    address_type_id: Optional[Int32] = Field(
        None, alias="AddressTypeId", description="Address format pattern ID."
    )
    formatted_address: Optional[str] = Field(
        None,
        alias="FormattedAddress",
        description="Address formatted according to local standards.",
    )
    location_formatted_address_tail: Optional[str] = Field(
        None,
        alias="LocationFormattedAddressTail",
        description="Tail part of formatted address.",
    )
    # notes: Optional[List[LocationNote]] = Field(None, alias='Notes') # Definition Missing, requires LocationNote model
    is_international: Optional[bool] = Field(
        None,
        alias="IsInternational",
        description="Indicates if the location is international.",
        exclude=True,
    )  # Exclude readOnly?
    address: Optional[str] = Field(
        None, alias="Address", description="Combined address string."
    )  # Potentially redundant with Address1/Address2 etc.
