from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_update_status import ServiceUpdateStatusOrStr


class DescribeServiceUpdatesMessage(SdkBaseModel):
    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    service_update_status: Optional[list[ServiceUpdateStatusOrStr]] = Field(default=UNSET, alias="ServiceUpdateStatus")
    """The status of the service update"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class DescribeServiceUpdatesMessageDict(TypedDict):
    service_update_name: NotRequired[str]
    service_update_status: NotRequired[list[ServiceUpdateStatusOrStr]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
