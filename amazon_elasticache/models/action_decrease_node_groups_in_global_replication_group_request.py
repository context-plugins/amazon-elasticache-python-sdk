from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDecreaseNodeGroupsInGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["DecreaseNodeGroupsInGlobalReplicationGroup"] = Field(
        default="DecreaseNodeGroupsInGlobalReplicationGroup", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    node_group_count: int = Field(alias="NodeGroupCount")
    """The number of node groups (shards) that results from the modification of the shard configuration"""

    global_node_groups_to_remove: Optional[list[str]] = Field(default=UNSET, alias="GlobalNodeGroupsToRemove")
    """If the value of NodeGroupCount is less than the current number of node groups (shards), then either
    NodeGroupsToRemove or NodeGroupsToRetain is required. GlobalNodeGroupsToRemove is a list of NodeGroupIds to remove
    from the cluster. ElastiCache will attempt to remove all node groups listed by GlobalNodeGroupsToRemove from the
    cluster."""

    global_node_groups_to_retain: Optional[list[str]] = Field(default=UNSET, alias="GlobalNodeGroupsToRetain")
    """If the value of NodeGroupCount is less than the current number of node groups (shards), then either
    NodeGroupsToRemove or NodeGroupsToRetain is required. GlobalNodeGroupsToRetain is a list of NodeGroupIds to retain
    from the cluster. ElastiCache will attempt to retain all node groups listed by GlobalNodeGroupsToRetain from the
    cluster."""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """Indicates that the shard reconfiguration process begins immediately. At present, the only permitted value for
    this parameter is true."""


class ActionDecreaseNodeGroupsInGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["DecreaseNodeGroupsInGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    node_group_count: int
    global_node_groups_to_remove: NotRequired[list[str]]
    global_node_groups_to_retain: NotRequired[list[str]]
    apply_immediately: bool
