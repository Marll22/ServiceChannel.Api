"""
WIP:
https://developer.servicechannel.com/guides/wh/about-webhooks/
"""

from datetime import datetime
from enum import StrEnum
from typing import List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel


class WebHookObjectType(StrEnum):
    WORK_ORDER = "WorkOrder"


class WebHookEventType(StrEnum):
    WORK_ORDER_CREATED = "WorkOrderCreated"
    WORK_ORDER_STATUS_CHANGED = "WorkOrderStatusChanged"


class Subscription(BaseServiceChannelModel):
    name: str = Field(alias="Name")
    event_types: list[WebHookEventType] = Field(alias="EventTypes")
    rules: dict[str, list[str]] | None = None


class CreateSubscriptionRequest(BaseServiceChannelModel):
    subscriptions: list[Subscription] = Field(alias="Subscriptions")
    enabled: bool = Field(True, alias="Enabled")
    name: str = Field(alias="Name")
    description: str = Field(alias="Description")
    url: str = Field(alias="Url")


class CreateSubscriptionResponse(BaseServiceChannelModel):
    id: int = Field(alias="Id")


class WebhookWorkOrderStatus(BaseServiceChannelModel):
    """Status object as it appears in the webhook."""

    primary: str = Field(..., alias="Primary")
    extended: Optional[str] = Field(None, alias="Extended")

    @property
    def status(self) -> str:
        """Returns the combined status."""
        return f"{self.primary}" + (f"/{self.extended}" if self.extended else "")

    @property
    def is_completed_confirmed(self) -> bool:
        """Checks if the Work Order is ready to create an invoice."""
        # Ensure status is not None before calling .lower()
        current_status = self.status
        if current_status is None:
            return False
        lowercase = current_status.lower()
        return "completed" in lowercase and "confirmed" in lowercase


class WebhookUpdatedBy(BaseServiceChannelModel):
    """'UpdatedBy' object as it appears in the webhook."""

    user_name: Optional[str] = Field(None, alias="UserName")
    provider_id: Optional[int] = Field(None, alias="ProviderId")


class WebhookWorkOrderObject(BaseServiceChannelModel):
    """
    Represents the 'Object' part of the WorkOrderStatusChanged webhook payload.
    This is a simplified/different structure compared to the full WorkOrder model
    (Which unfortunately Api docs do not mention)
    """

    linked_wor_order_ids: Optional[List[int]] = Field(
        None, alias="LinkedWorOrderIds"
    )  # Corrected typo from your JSON example
    id: int = Field(..., alias="Id")
    number: Optional[str] = Field(None, alias="Number")
    purchase_number: Optional[str] = Field(None, alias="PurchaseNumber")
    subscriber_id: Optional[int] = Field(None, alias="SubscriberId")
    provider_id: Optional[int] = Field(None, alias="ProviderId")
    provider_name: Optional[str] = Field(None, alias="ProviderName")
    location_id: Optional[int] = Field(None, alias="LocationId")
    location_name: Optional[str] = Field(None, alias="LocationName")
    location_store_id: Optional[str] = Field(None, alias="LocationStoreId")
    status: WebhookWorkOrderStatus = Field(
        ..., alias="Status"
    )  # Using the specific webhook status model
    caller: Optional[str] = Field(None, alias="Caller")
    created_by: Optional[str] = Field(None, alias="CreatedBy")
    updated_by: Optional[WebhookUpdatedBy] = Field(None, alias="UpdatedBy")
    call_date: Optional[datetime] = Field(None, alias="CallDate")
    priority: Optional[str] = Field(None, alias="Priority")
    trade: Optional[str] = Field(None, alias="Trade")
    scheduled_date: Optional[datetime] = Field(None, alias="ScheduledDate")
    updated_date: Optional[datetime] = Field(None, alias="UpdatedDate")
    scheduled_date_dto: Optional[str] = Field(
        None, alias="ScheduledDate_DTO"
    )  # Keeping as str if timezone handling is complex or not needed for this field
    completed_date: Optional[datetime] = Field(None, alias="CompletedDate")
    expiration_date: Optional[datetime] = Field(None, alias="ExpirationDate")
    description: Optional[str] = Field(None, alias="Description")
    category: Optional[str] = Field(None, alias="Category")
    nte: Optional[float] = Field(None, alias="Nte")
    currency_alphabetical_code: Optional[str] = Field(
        None, alias="CurrencyAlphabeticalCode"
    )
    source: Optional[str] = Field(None, alias="Source")
    # "Attachments": [] is intentionally ignored due to `extra='ignore'` and not defining it.

    @property
    def sc_work_order_view_url(self) -> str:
        return f"https://www.servicechannel.com/sc/wo/Workorders/index?id={self.id}"


class ServiceChannelWebhookEvent(BaseServiceChannelModel):
    """
    Represents the overall structure of the ServiceChannel webhook event,
    using the specific WebhookWorkOrderObject.
    """

    Object: WebhookWorkOrderObject
    EventType: str
