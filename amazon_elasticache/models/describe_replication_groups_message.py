from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeReplicationGroupsMessage(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The identifier for the replication group to be described. This parameter is not case sensitive. If you do not
    specify this parameter, information about all replication groups is returned."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class DescribeReplicationGroupsMessageDict(TypedDict):
    replication_group_id: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
