from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRebalanceSlotsInGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["RebalanceSlotsInGlobalReplicationGroup"] = Field(
        default="RebalanceSlotsInGlobalReplicationGroup", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """If True, redistribution is applied immediately."""


class ActionRebalanceSlotsInGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["RebalanceSlotsInGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    apply_immediately: bool
