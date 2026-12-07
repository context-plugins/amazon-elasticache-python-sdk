from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RebootCacheClusterMessage(SdkBaseModel):
    cache_cluster_id: str = Field(alias="CacheClusterId")
    """The cluster identifier. This parameter is stored as a lowercase string."""

    cache_node_ids_to_reboot: list[str] = Field(alias="CacheNodeIdsToReboot")
    """A list of cache node IDs to reboot. A node ID is a numeric identifier (0001, 0002, etc.). To reboot an entire
    cluster, specify all of the cache node IDs."""


class RebootCacheClusterMessageDict(TypedDict):
    cache_cluster_id: str
    cache_node_ids_to_reboot: list[str]
