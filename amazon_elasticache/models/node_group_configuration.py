from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NodeGroupConfiguration(SdkBaseModel):
    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """Either the ElastiCache supplied 4-digit id or a user supplied id for the node group these configuration values
    apply to."""

    slots: Optional[str] = Field(default=UNSET, alias="Slots")
    """A string that specifies the keyspace for a particular node group. Keyspaces range from 0 to 16,383. The string is
    in the format startkey-endkey. Example: "0-3999"
    """

    replica_count: Optional[int] = Field(default=UNSET, alias="ReplicaCount")
    """The number of read replica nodes in this node group (shard)."""

    primary_availability_zone: Optional[str] = Field(default=UNSET, alias="PrimaryAvailabilityZone")
    """The Availability Zone where the primary node of this node group (shard) is launched."""

    replica_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="ReplicaAvailabilityZones")
    """A list of Availability Zones to be used for the read replicas. The number of Availability Zones in this list must
    match the value of ReplicaCount or ReplicasPerNodeGroup if not specified."""

    primary_outpost_arn: Optional[str] = Field(default=UNSET, alias="PrimaryOutpostArn")
    """The outpost ARN of the primary node."""

    replica_outpost_arns: Optional[list[str]] = Field(default=UNSET, alias="ReplicaOutpostArns")
    """The outpost ARN of the node replicas."""


class NodeGroupConfigurationDict(TypedDict):
    node_group_id: NotRequired[str]
    slots: NotRequired[str]
    replica_count: NotRequired[int]
    primary_availability_zone: NotRequired[str]
    replica_availability_zones: NotRequired[list[str]]
    primary_outpost_arn: NotRequired[str]
    replica_outpost_arns: NotRequired[list[str]]
