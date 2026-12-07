from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_cluster import CacheCluster, CacheClusterDict


class RebootCacheClusterResult(SdkBaseModel):
    cache_cluster: Optional[CacheCluster] = Field(default=UNSET, alias="CacheCluster")


class RebootCacheClusterResultDict(TypedDict):
    cache_cluster: NotRequired[CacheClusterDict]
