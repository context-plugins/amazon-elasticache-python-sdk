from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeCacheEngineVersionsRequest(SdkBaseModel):
    action: Literal["DescribeCacheEngineVersions"] = Field(default="DescribeCacheEngineVersions", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The cache engine to return. Valid values: memcached | redis"""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The cache engine version to return. Example: 1.4.14"""

    cache_parameter_group_family: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupFamily")
    """The name of a specific cache parameter group family to return details for. Valid values are: memcached1.4 |
    memcached1.5 | memcached1.6 | redis2.6 | redis2.8 | redis3.2 | redis4.0 | redis5.0 | redis6.x | redis6.2 | redis7 |
    valkey7 Constraints: Must be 1 to 255 alphanumeric characters First character must be a letter Cannot end with a
    hyphen or contain two consecutive hyphens"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""

    default_only: Optional[bool] = Field(default=UNSET, alias="DefaultOnly")
    """If true, specifies that only the default version of the specified engine or engine and major version combination
    is to be returned."""


class ActionDescribeCacheEngineVersionsRequestDict(TypedDict):
    action: Literal["DescribeCacheEngineVersions"]
    version: Literal["2015-02-02"]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    cache_parameter_group_family: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
    default_only: NotRequired[bool]
