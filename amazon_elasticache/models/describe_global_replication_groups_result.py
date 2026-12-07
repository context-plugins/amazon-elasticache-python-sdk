from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_replication_group import GlobalReplicationGroup, GlobalReplicationGroupDict


class DescribeGlobalReplicationGroupsResult(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. >"""

    global_replication_groups: Optional[list[GlobalReplicationGroup]] = Field(
        default=UNSET, alias="GlobalReplicationGroups"
    )
    """Indicates the slot configuration and global identifier for each slice group."""


class DescribeGlobalReplicationGroupsResultDict(TypedDict):
    marker: NotRequired[str]
    global_replication_groups: NotRequired[list[GlobalReplicationGroupDict]]
