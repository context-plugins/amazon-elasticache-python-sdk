from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeCacheClustersRequest(SdkBaseModel):
    action: Literal["DescribeCacheClusters"] = Field(default="DescribeCacheClusters", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The user-supplied cluster identifier. If this parameter is specified, only information about that specific
    cluster is returned. This parameter isn't case sensitive."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    show_cache_node_info: Optional[bool] = Field(default=UNSET, alias="ShowCacheNodeInfo")
    """An optional flag that can be included in the DescribeCacheCluster request to retrieve information about the
    individual cache nodes."""

    show_cache_clusters_not_in_replication_groups: Optional[bool] = Field(
        default=UNSET, alias="ShowCacheClustersNotInReplicationGroups"
    )
    """An optional flag that can be included in the DescribeCacheCluster request to show only nodes (API/CLI: clusters)
    that are not members of a replication group. In practice, this means Memcached and single node Valkey or Redis OSS
    clusters."""


class ActionDescribeCacheClustersRequestDict(TypedDict):
    action: Literal["DescribeCacheClusters"]
    version: Literal["2015-02-02"]
    cache_cluster_id: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    show_cache_node_info: NotRequired[bool]
    show_cache_clusters_not_in_replication_groups: NotRequired[bool]
