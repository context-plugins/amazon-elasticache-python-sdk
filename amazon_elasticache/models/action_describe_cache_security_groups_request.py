from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeCacheSecurityGroupsRequest(SdkBaseModel):
    action: Literal["DescribeCacheSecurityGroups"] = Field(default="DescribeCacheSecurityGroups", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_security_group_name: Optional[str] = Field(default=UNSET, alias="CacheSecurityGroupName")
    """The name of the cache security group to return details for."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class ActionDescribeCacheSecurityGroupsRequestDict(TypedDict):
    action: Literal["DescribeCacheSecurityGroups"]
    version: Literal["2015-02-02"]
    cache_security_group_name: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
