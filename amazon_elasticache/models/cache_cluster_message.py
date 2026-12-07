from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_cluster import CacheCluster, CacheClusterDict


class CacheClusterMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    cache_clusters: Optional[list[CacheCluster]] = Field(default=UNSET, alias="CacheClusters")
    """A list of clusters. Each item in the list contains detailed information about one cluster."""


class CacheClusterMessageDict(TypedDict):
    marker: NotRequired[str]
    cache_clusters: NotRequired[list[CacheClusterDict]]
