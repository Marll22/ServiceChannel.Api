from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import DateTime, Int32


class ActionResolveDetails(BaseServiceChannelModel):
    """Details about the resolution of an action."""

    resolved_by_user_id: Optional[Int32] = Field(
        None, alias="ResolvedByUserId", description="User ID who resolved the action."
    )
    resolved_date: Optional[DateTime] = Field(
        None, alias="ResolvedDate", description="Date the action was resolved."
    )
    is_resolved: bool = Field(
        False, alias="IsResolved", description="Indicates if the action is resolved."
    )
