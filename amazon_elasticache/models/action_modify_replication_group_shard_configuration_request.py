from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resharding_configuration import ReshardingConfiguration, ReshardingConfigurationDict


class ActionModifyReplicationGroupShardConfigurationRequest(SdkBaseModel):
    action: Literal["ModifyReplicationGroupShardConfiguration"] = Field(
        default="ModifyReplicationGroupShardConfiguration", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the Valkey or Redis OSS (cluster mode enabled) cluster (replication group) on which the shards are to
    be configured."""

    node_group_count: int = Field(alias="NodeGroupCount")
    """The number of node groups (shards) that results from the modification of the shard configuration."""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """Indicates that the shard reconfiguration process begins immediately. At present, the only permitted value for
    this parameter is true. Value: true"""

    resharding_configuration: Optional[list[ReshardingConfiguration]] = Field(
        default=UNSET, alias="ReshardingConfiguration"
    )
    """Specifies the preferred availability zones for each node group in the cluster. If the value of NodeGroupCount is
    greater than the current number of node groups (shards), you can use this parameter to specify the preferred
    availability zones of the cluster's shards. If you omit this parameter ElastiCache selects availability zones for
    you. You can specify this parameter only if the value of NodeGroupCount is greater than the current number of node
    groups (shards)."""

    node_groups_to_remove: Optional[list[str]] = Field(default=UNSET, alias="NodeGroupsToRemove")
    """If the value of NodeGroupCount is less than the current number of node groups (shards), then either
    NodeGroupsToRemove or NodeGroupsToRetain is required. NodeGroupsToRemove is a list of NodeGroupIds to remove from
    the cluster. ElastiCache will attempt to remove all node groups listed by NodeGroupsToRemove from the cluster."""

    node_groups_to_retain: Optional[list[str]] = Field(default=UNSET, alias="NodeGroupsToRetain")
    """If the value of NodeGroupCount is less than the current number of node groups (shards), then either
    NodeGroupsToRemove or NodeGroupsToRetain is required. NodeGroupsToRetain is a list of NodeGroupIds to retain in the
    cluster. ElastiCache will attempt to remove all node groups except those listed by NodeGroupsToRetain from the
    cluster."""


class ActionModifyReplicationGroupShardConfigurationRequestDict(TypedDict):
    action: Literal["ModifyReplicationGroupShardConfiguration"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    node_group_count: int
    apply_immediately: bool
    resharding_configuration: NotRequired[list[ReshardingConfigurationDict]]
    node_groups_to_remove: NotRequired[list[str]]
    node_groups_to_retain: NotRequired[list[str]]
