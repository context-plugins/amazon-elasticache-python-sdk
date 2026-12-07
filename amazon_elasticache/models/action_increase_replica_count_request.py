from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configure_shard import ConfigureShard, ConfigureShardDict


class ActionIncreaseReplicaCountRequest(SdkBaseModel):
    action: Literal["IncreaseReplicaCount"] = Field(default="IncreaseReplicaCount", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The id of the replication group to which you want to add replica nodes."""

    new_replica_count: Optional[int] = Field(default=UNSET, alias="NewReplicaCount")
    """The number of read replica nodes you want at the completion of this operation. For Valkey or Redis OSS (cluster
    mode disabled) replication groups, this is the number of replica nodes in the replication group. For Valkey or Redis
    OSS (cluster mode enabled) replication groups, this is the number of replica nodes in each of the replication
    group's node groups."""

    replica_configuration: Optional[list[ConfigureShard]] = Field(default=UNSET, alias="ReplicaConfiguration")
    """A list of ConfigureShard objects that can be used to configure each shard in a Valkey or Redis OSS (cluster mode
    enabled) replication group. The ConfigureShard has three members: NewReplicaCount, NodeGroupId, and
    PreferredAvailabilityZones."""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """If True, the number of replica nodes is increased immediately. ApplyImmediately=False is not currently
    supported."""


class ActionIncreaseReplicaCountRequestDict(TypedDict):
    action: Literal["IncreaseReplicaCount"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    new_replica_count: NotRequired[int]
    replica_configuration: NotRequired[list[ConfigureShardDict]]
    apply_immediately: bool
