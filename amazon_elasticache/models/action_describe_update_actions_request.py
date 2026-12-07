from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_update_status import ServiceUpdateStatusOrStr
from .enums.update_action_status import UpdateActionStatusOrStr
from .time_range_filter import TimeRangeFilter, TimeRangeFilterDict


class ActionDescribeUpdateActionsRequest(SdkBaseModel):
    action: Literal["DescribeUpdateActions"] = Field(default="DescribeUpdateActions", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    replication_group_ids: Optional[list[str]] = Field(default=UNSET, alias="ReplicationGroupIds")
    """The replication group IDs"""

    cache_cluster_ids: Optional[list[str]] = Field(default=UNSET, alias="CacheClusterIds")
    """The cache cluster IDs"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached."""

    service_update_status: Optional[list[ServiceUpdateStatusOrStr]] = Field(default=UNSET, alias="ServiceUpdateStatus")
    """The status of the service update"""

    service_update_time_range: Optional[TimeRangeFilter] = Field(default=UNSET, alias="ServiceUpdateTimeRange")
    update_action_status: Optional[list[UpdateActionStatusOrStr]] = Field(default=UNSET, alias="UpdateActionStatus")
    """The status of the update action."""

    show_node_level_update_status: Optional[bool] = Field(default=UNSET, alias="ShowNodeLevelUpdateStatus")
    """Dictates whether to include node level update status in the response"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class ActionDescribeUpdateActionsRequestDict(TypedDict):
    action: Literal["DescribeUpdateActions"]
    version: Literal["2015-02-02"]
    service_update_name: NotRequired[str]
    replication_group_ids: NotRequired[list[str]]
    cache_cluster_ids: NotRequired[list[str]]
    engine: NotRequired[str]
    service_update_status: NotRequired[list[ServiceUpdateStatusOrStr]]
    service_update_time_range: NotRequired[TimeRangeFilterDict]
    update_action_status: NotRequired[list[UpdateActionStatusOrStr]]
    show_node_level_update_status: NotRequired[bool]
    max_records: NotRequired[int]
    marker: NotRequired[str]
