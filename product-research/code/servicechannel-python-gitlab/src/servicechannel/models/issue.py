from __future__ import annotations

from typing import Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import Int32


class IssueChoice(BaseServiceChannelModel):
    """Represents the selected issue details during WO creation."""

    setup_id: Optional[Int32] = Field(None, alias="SetupId")
    area_id: Optional[Int32] = Field(None, alias="AreaId")
    area_name: Optional[str] = Field(None, alias="AreaName")
    problem_type: Optional[str] = Field(None, alias="ProblemType")
    equipment_type: Optional[str] = Field(None, alias="EquipmentType")
    problem_code: Optional[str] = Field(None, alias="ProblemCode")


class IssueTicketInformation(BaseServiceChannelModel):
    """Detailed information about the issue ticket origin."""

    id: Optional[Int32] = Field(None, alias="Id")
    area_id: Optional[Int32] = Field(None, alias="AreaId")
    area_name: Optional[str] = Field(None, alias="AreaName")
    problem_group: Optional[str] = Field(None, alias="ProblemGroup")
    equipment: Optional[str] = Field(None, alias="Equipment")
    problem_code: Optional[str] = Field(None, alias="ProblemCode")
    ticket_type: Optional[str] = Field(None, alias="TicketType")
    setup_id: Optional[Int32] = Field(None, alias="SetupId")


class ResolutionCodesAndRootCause(BaseServiceChannelModel):
    """Represents resolution or root cause code."""

    id: Optional[Int32] = Field(
        None, alias="Id", description="ID of the resolution code or root cause."
    )
    text: Optional[str] = Field(
        None, alias="Text", description="Text description of the code/cause."
    )
    asset_category_id: Optional[Int32] = Field(
        None,
        alias="AssetCategoryId",
        description="Associated asset category ID, if applicable.",
    )
