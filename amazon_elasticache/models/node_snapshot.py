from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .node_group_configuration import NodeGroupConfiguration, NodeGroupConfigurationDict


class NodeSnapshot(SdkBaseModel):
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """A unique identifier for the source cluster."""

    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """A unique identifier for the source node group (shard)."""

    cache_node_id: Optional[str] = Field(default=UNSET, alias="CacheNodeId")
    """The cache node identifier for the node in the source cluster."""

    node_group_configuration: Optional[NodeGroupConfiguration] = Field(default=UNSET, alias="NodeGroupConfiguration")
    cache_size: Optional[str] = Field(default=UNSET, alias="CacheSize")
    """The size of the cache on the source cache node."""

    cache_node_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CacheNodeCreateTime")
    """The date and time when the cache node was created in the source cluster."""

    snapshot_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SnapshotCreateTime")
    """The date and time when the source node's metadata and cache data set was obtained for the snapshot."""


class NodeSnapshotDict(TypedDict):
    cache_cluster_id: NotRequired[str]
    node_group_id: NotRequired[str]
    cache_node_id: NotRequired[str]
    node_group_configuration: NotRequired[NodeGroupConfigurationDict]
    cache_size: NotRequired[str]
    cache_node_create_time: NotRequired[RFC3339DateTime]
    snapshot_create_time: NotRequired[RFC3339DateTime]
