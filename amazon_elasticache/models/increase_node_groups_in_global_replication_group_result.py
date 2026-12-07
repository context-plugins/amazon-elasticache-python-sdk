from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_replication_group import GlobalReplicationGroup, GlobalReplicationGroupDict


class IncreaseNodeGroupsInGlobalReplicationGroupResult(SdkBaseModel):
    global_replication_group: Optional[GlobalReplicationGroup] = Field(default=UNSET, alias="GlobalReplicationGroup")


class IncreaseNodeGroupsInGlobalReplicationGroupResultDict(TypedDict):
    global_replication_group: NotRequired[GlobalReplicationGroupDict]
