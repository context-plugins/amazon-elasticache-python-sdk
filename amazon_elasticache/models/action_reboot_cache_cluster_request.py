from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRebootCacheClusterRequest(SdkBaseModel):
    action: Literal["RebootCacheCluster"] = Field(default="RebootCacheCluster", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: str = Field(alias="CacheClusterId")
    """The cluster identifier. This parameter is stored as a lowercase string."""

    cache_node_ids_to_reboot: list[str] = Field(alias="CacheNodeIdsToReboot")
    """A list of cache node IDs to reboot. A node ID is a numeric identifier (0001, 0002, etc.). To reboot an entire
    cluster, specify all of the cache node IDs."""


class ActionRebootCacheClusterRequestDict(TypedDict):
    action: Literal["RebootCacheCluster"]
    version: Literal["2015-02-02"]
    cache_cluster_id: str
    cache_node_ids_to_reboot: list[str]
