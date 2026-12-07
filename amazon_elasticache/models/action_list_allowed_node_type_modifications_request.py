from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListAllowedNodeTypeModificationsRequest(SdkBaseModel):
    action: Literal["ListAllowedNodeTypeModifications"] = Field(
        default="ListAllowedNodeTypeModifications", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The name of the cluster you want to scale up to a larger node instanced type. ElastiCache uses the cluster id to
    identify the current node type of this cluster and from that to create a list of node types you can scale up to. You
    must provide a value for either the CacheClusterId or the ReplicationGroupId."""

    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The name of the replication group want to scale up to a larger node type. ElastiCache uses the replication group
    id to identify the current node type being used by this replication group, and from that to create a list of node
    types you can scale up to. You must provide a value for either the CacheClusterId or the ReplicationGroupId."""


class ActionListAllowedNodeTypeModificationsRequestDict(TypedDict):
    action: Literal["ListAllowedNodeTypeModifications"]
    version: Literal["2015-02-02"]
    cache_cluster_id: NotRequired[str]
    replication_group_id: NotRequired[str]
