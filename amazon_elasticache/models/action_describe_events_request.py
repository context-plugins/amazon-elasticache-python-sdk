from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source_type import SourceTypeOrStr


class ActionDescribeEventsRequest(SdkBaseModel):
    action: Literal["DescribeEvents"] = Field(default="DescribeEvents", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    source_identifier: Optional[str] = Field(default=UNSET, alias="SourceIdentifier")
    """The identifier of the event source for which events are returned. If not specified, all sources are included in
    the response."""

    source_type: Optional[SourceTypeOrStr] = Field(default=UNSET, alias="SourceType")
    """The event source to retrieve events for. If no value is specified, all events are returned."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The beginning of the time interval to retrieve events for, specified in ISO 8601 format. Example:
    2017-03-30T07:03:49.555Z"""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time interval for which to retrieve events, specified in ISO 8601 format. Example:
    2017-03-30T07:03:49.555Z"""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The number of minutes worth of events to retrieve."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class ActionDescribeEventsRequestDict(TypedDict):
    action: Literal["DescribeEvents"]
    version: Literal["2015-02-02"]
    source_identifier: NotRequired[str]
    source_type: NotRequired[SourceTypeOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    max_records: NotRequired[int]
    marker: NotRequired[str]
