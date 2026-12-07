from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeGlobalReplicationGroupsRequest(SdkBaseModel):
    action: Literal["DescribeGlobalReplicationGroups"] = Field(
        default="DescribeGlobalReplicationGroups", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: Optional[str] = Field(default=UNSET, alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    show_member_info: Optional[bool] = Field(default=UNSET, alias="ShowMemberInfo")
    """Returns the list of members that comprise the Global datastore."""


class ActionDescribeGlobalReplicationGroupsRequestDict(TypedDict):
    action: Literal["DescribeGlobalReplicationGroups"]
    version: Literal["2015-02-02"]
    global_replication_group_id: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    show_member_info: NotRequired[bool]
