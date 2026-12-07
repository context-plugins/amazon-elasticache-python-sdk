from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_cluster import CacheCluster, CacheClusterDict


class CreateCacheClusterResult(SdkBaseModel):
    cache_cluster: Optional[CacheCluster] = Field(default=UNSET, alias="CacheCluster")


class CreateCacheClusterResultDict(TypedDict):
    cache_cluster: NotRequired[CacheClusterDict]
