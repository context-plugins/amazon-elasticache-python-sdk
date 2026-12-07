from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeEngineDefaultParametersRequest(SdkBaseModel):
    action: Literal["DescribeEngineDefaultParameters"] = Field(
        default="DescribeEngineDefaultParameters", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_parameter_group_family: str = Field(alias="CacheParameterGroupFamily")
    """The name of the cache parameter group family. Valid values are: memcached1.4 | memcached1.5 | memcached1.6 |
    redis2.6 | redis2.8 | redis3.2 | redis4.0 | redis5.0 | redis6.x | redis6.2 | redis7"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class ActionDescribeEngineDefaultParametersRequestDict(TypedDict):
    action: Literal["DescribeEngineDefaultParameters"]
    version: Literal["2015-02-02"]
    cache_parameter_group_family: str
    max_records: NotRequired[int]
    marker: NotRequired[str]
