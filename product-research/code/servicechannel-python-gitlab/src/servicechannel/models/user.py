from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import ConfigDict, Field

from .base import BaseServiceChannelModel

from .types import Int32, Int64, LoginType


class User(BaseServiceChannelModel):
    """Represents a user."""

    id: Optional[Int32] = Field(None, alias="Id", description="User ID.")
    auth_user_id: Optional[Int64] = Field(
        None, alias="AuthUserId", description="Authentication User ID."
    )
    user_name: Optional[str] = Field(None, alias="UserName", description="Username.")
    full_name: Optional[str] = Field(
        None, alias="FullName", description="User's full name."
    )
    email: Optional[str] = Field(
        None, alias="Email", description="User's email address."
    )
    login_type: Optional[LoginType] = Field(
        None, alias="LoginType", description="Method used for login."
    )
    subscriber_id: Optional[Int32] = Field(
        None, alias="SubscriberId", description="Associated Subscriber ID."
    )
    provider_id: Optional[Int32] = Field(
        None, alias="ProviderId", description="Associated Provider ID."
    )


class LevelInfo(BaseServiceChannelModel):
    """Represents user level information, often nested within user details."""

    user_id: Optional[Int32] = Field(
        None, alias="UserId", description="User ID associated with this level info."
    )
    location_ids: Optional[List[Int32]] = Field(
        None,
        alias="LocationIds",
        description="List of location IDs associated with the user level.",
    )
    level_id: Optional[Int32] = Field(
        None, alias="LevelId", description="Numeric identifier of the user's level."
    )
    level_name: Optional[str] = Field(
        None, alias="LevelName", description="Name of the user's level."
    )
    order: Optional[Int32] = Field(
        None, alias="Order", description="Order or sequence of the level."
    )
    # Using Dict[str, List[Int32]] for the object with dynamic keys mapping to lists of ints
    users_locations: Optional[Dict[str, List[Int32]]] = Field(
        None,
        alias="UsersLocations",
        description="Mapping of user groups/properties to associated location IDs.",
    )
    category_change: bool = Field(
        False,
        alias="CategoryChange",
        description="Permission flag indicating if the user can change the category.",
    )
    priority_change: bool = Field(
        False,
        alias="PriorityChange",
        description="Permission flag indicating if the user can change the priority.",
    )
    code_change: bool = Field(
        False,
        alias="CodeChange",
        description="Permission flag indicating if the user can change codes.",
    )
    division_id: Optional[Int32] = Field(
        None,
        alias="DivisionId",
        description="Division ID associated with the user level.",
    )


class AssigneeUser(BaseServiceChannelModel):
    """Represents the user assigned to an item (e.g., WorkOrder)."""

    user_id: Optional[Int32] = Field(
        None, alias="UserId", description="User ID of the assignee."
    )
    user_name: Optional[str] = Field(
        None, alias="UserName", description="Username of the assignee."
    )
