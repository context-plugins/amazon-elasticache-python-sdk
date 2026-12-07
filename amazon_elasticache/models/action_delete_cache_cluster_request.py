from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteCacheClusterRequest(SdkBaseModel):
    action: Literal["DeleteCacheCluster"] = Field(default="DeleteCacheCluster", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: str = Field(alias="CacheClusterId")
    """The cluster identifier for the cluster to be deleted. This parameter is not case sensitive."""

    final_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="FinalSnapshotIdentifier")
    """The user-supplied name of a final cluster snapshot. This is the unique name that identifies the snapshot.
    ElastiCache creates the snapshot, and then deletes the cluster immediately afterward."""


class ActionDeleteCacheClusterRequestDict(TypedDict):
    action: Literal["DeleteCacheCluster"]
    version: Literal["2015-02-02"]
    cache_cluster_id: str
    final_snapshot_identifier: NotRequired[str]
