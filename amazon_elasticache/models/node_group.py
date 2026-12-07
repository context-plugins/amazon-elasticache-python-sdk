from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict
from .node_group_member import NodeGroupMember, NodeGroupMemberDict


class NodeGroup(SdkBaseModel):
    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """The identifier for the node group (shard). A Valkey or Redis OSS (cluster mode disabled) replication group
    contains only 1 node group; therefore, the node group ID is 0001. A Valkey or Redis OSS (cluster mode enabled)
    replication group contains 1 to 90 node groups numbered 0001 to 0090. Optionally, the user can provide the id for a
    node group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current state of this replication group - creating, available, modifying, deleting."""

    primary_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="PrimaryEndpoint")
    reader_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="ReaderEndpoint")
    slots: Optional[str] = Field(default=UNSET, alias="Slots")
    """The keyspace for this node group (shard)."""

    node_group_members: Optional[list[NodeGroupMember]] = Field(default=UNSET, alias="NodeGroupMembers")
    """A list containing information about individual nodes within the node group (shard)."""


class NodeGroupDict(TypedDict):
    node_group_id: NotRequired[str]
    status: NotRequired[str]
    primary_endpoint: NotRequired[EndpointDict]
    reader_endpoint: NotRequired[EndpointDict]
    slots: NotRequired[str]
    node_group_members: NotRequired[list[NodeGroupMemberDict]]
