from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfigureShard(SdkBaseModel):
    node_group_id: str = Field(alias="NodeGroupId")
    """The 4-digit id for the node group you are configuring. For Valkey or Redis OSS (cluster mode disabled)
    replication groups, the node group id is always 0001. To find a Valkey or Redis OSS (cluster mode enabled)'s node
    group's (shard's) id, see Finding a Shard's Id."""

    new_replica_count: int = Field(alias="NewReplicaCount")
    """The number of replicas you want in this node group at the end of this operation. The maximum value for
    NewReplicaCount is 5. The minimum value depends upon the type of Valkey or Redis OSS replication group you are
    working with. The minimum number of replicas in a shard or replication group is: Valkey or Redis OSS (cluster mode
    disabled) If Multi-AZ: 1 If Multi-AZ: 0 Valkey or Redis OSS (cluster mode enabled): 0 (though you will not be able
    to failover to a replica if your primary node fails)"""

    preferred_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="PreferredAvailabilityZones")
    """A list of PreferredAvailabilityZone strings that specify which availability zones the replication group's nodes
    are to be in. The nummber of PreferredAvailabilityZone values must equal the value of NewReplicaCount plus 1 to
    account for the primary node. If this member of ReplicaConfiguration is omitted, ElastiCache selects the
    availability zone for each of the replicas."""

    preferred_outpost_arns: Optional[list[str]] = Field(default=UNSET, alias="PreferredOutpostArns")
    """The outpost ARNs in which the cache cluster is created."""


class ConfigureShardDict(TypedDict):
    node_group_id: str
    new_replica_count: int
    preferred_availability_zones: NotRequired[list[str]]
    preferred_outpost_arns: NotRequired[list[str]]
