from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class NodeGroupMember(SdkBaseModel):
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The ID of the cluster to which the node belongs."""

    cache_node_id: Optional[str] = Field(default=UNSET, alias="CacheNodeId")
    """The ID of the node within its cluster. A node ID is a numeric identifier (0001, 0002, etc.)."""

    read_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="ReadEndpoint")
    preferred_availability_zone: Optional[str] = Field(default=UNSET, alias="PreferredAvailabilityZone")
    """The name of the Availability Zone in which the node is located."""

    preferred_outpost_arn: Optional[str] = Field(default=UNSET, alias="PreferredOutpostArn")
    """The outpost ARN of the node group member."""

    current_role: Optional[str] = Field(default=UNSET, alias="CurrentRole")
    """The role that is currently assigned to the node - primary or replica. This member is only applicable for Valkey
    or Redis OSS (cluster mode disabled) replication groups."""


class NodeGroupMemberDict(TypedDict):
    cache_cluster_id: NotRequired[str]
    cache_node_id: NotRequired[str]
    read_endpoint: NotRequired[EndpointDict]
    preferred_availability_zone: NotRequired[str]
    preferred_outpost_arn: NotRequired[str]
    current_role: NotRequired[str]
