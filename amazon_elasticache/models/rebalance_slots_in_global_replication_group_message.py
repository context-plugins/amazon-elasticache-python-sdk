from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RebalanceSlotsInGlobalReplicationGroupMessage(SdkBaseModel):
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """If True, redistribution is applied immediately."""


class RebalanceSlotsInGlobalReplicationGroupMessageDict(TypedDict):
    global_replication_group_id: str
    apply_immediately: bool
