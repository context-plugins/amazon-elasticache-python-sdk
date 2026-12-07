from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeSnapshotsRequest(SdkBaseModel):
    action: Literal["DescribeSnapshots"] = Field(default="DescribeSnapshots", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """A user-supplied replication group identifier. If this parameter is specified, only snapshots associated with that
    specific replication group are described."""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """A user-supplied cluster identifier. If this parameter is specified, only snapshots associated with that specific
    cluster are described."""

    snapshot_name: Optional[str] = Field(default=UNSET, alias="SnapshotName")
    """A user-supplied name of the snapshot. If this parameter is specified, only this snapshot are described."""

    snapshot_source: Optional[str] = Field(default=UNSET, alias="SnapshotSource")
    """If set to system, the output shows snapshots that were automatically created by ElastiCache. If set to user the
    output shows snapshots that were manually created. If omitted, the output shows both automatically and manually
    created snapshots."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 50 Constraints:
    minimum 20; maximum 50."""

    show_node_group_config: Optional[bool] = Field(default=UNSET, alias="ShowNodeGroupConfig")
    """A Boolean value which if true, the node group (shard) configuration is included in the snapshot description."""


class ActionDescribeSnapshotsRequestDict(TypedDict):
    action: Literal["DescribeSnapshots"]
    version: Literal["2015-02-02"]
    replication_group_id: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    snapshot_name: NotRequired[str]
    snapshot_source: NotRequired[str]
    marker: NotRequired[str]
    max_records: NotRequired[int]
    show_node_group_config: NotRequired[bool]
