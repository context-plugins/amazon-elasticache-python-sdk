from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeCacheParametersMessage(SdkBaseModel):
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of a specific cache parameter group to return details for."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The parameter types to return. Valid values: user | system | engine-default"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class DescribeCacheParametersMessageDict(TypedDict):
    cache_parameter_group_name: str
    source: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
