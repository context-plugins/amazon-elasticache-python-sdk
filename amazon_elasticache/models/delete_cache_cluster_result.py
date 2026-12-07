from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_cluster import CacheCluster, CacheClusterDict


class DeleteCacheClusterResult(SdkBaseModel):
    cache_cluster: Optional[CacheCluster] = Field(default=UNSET, alias="CacheCluster")


class DeleteCacheClusterResultDict(TypedDict):
    cache_cluster: NotRequired[CacheClusterDict]
