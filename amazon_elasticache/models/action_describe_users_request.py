from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeUsersRequest(SdkBaseModel):
    action: Literal["DescribeUsers"] = Field(default="DescribeUsers", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The ID of the user."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filter to determine the list of User IDs to return."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords. >"""


class ActionDescribeUsersRequestDict(TypedDict):
    action: Literal["DescribeUsers"]
    version: Literal["2015-02-02"]
    engine: NotRequired[str]
    user_id: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
