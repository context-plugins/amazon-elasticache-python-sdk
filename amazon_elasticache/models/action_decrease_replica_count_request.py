from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configure_shard import ConfigureShard, ConfigureShardDict


class ActionDecreaseReplicaCountRequest(SdkBaseModel):
    action: Literal["DecreaseReplicaCount"] = Field(default="DecreaseReplicaCount", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The id of the replication group from which you want to remove replica nodes."""

    new_replica_count: Optional[int] = Field(default=UNSET, alias="NewReplicaCount")
    """The number of read replica nodes you want at the completion of this operation. For Valkey or Redis OSS (cluster
    mode disabled) replication groups, this is the number of replica nodes in the replication group. For Valkey or Redis
    OSS (cluster mode enabled) replication groups, this is the number of replica nodes in each of the replication
    group's node groups. The minimum number of replicas in a shard or replication group is: Valkey or Redis OSS (cluster
    mode disabled) If Multi-AZ is enabled: 1 If Multi-AZ is not enabled: 0 Valkey or Redis OSS (cluster mode enabled): 0
    (though you will not be abl"""

    replica_configuration: Optional[list[ConfigureShard]] = Field(default=UNSET, alias="ReplicaConfiguration")
    """A list of ConfigureShard objects that can be used to configure each shard in a Valkey or Redis OSS replication
    group. The ConfigureShard has three members: NewReplicaCount, NodeGroupId, and PreferredAvailabilityZones."""

    replicas_to_remove: Optional[list[str]] = Field(default=UNSET, alias="ReplicasToRemove")
    """A list of the node ids to remove from the replication group or node group (shard)."""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """If True, the number of replica nodes is decreased immediately. ApplyImmediately=False is not currently
    supported."""


class ActionDecreaseReplicaCountRequestDict(TypedDict):
    action: Literal["DecreaseReplicaCount"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    new_replica_count: NotRequired[int]
    replica_configuration: NotRequired[list[ConfigureShardDict]]
    replicas_to_remove: NotRequired[list[str]]
    apply_immediately: bool
