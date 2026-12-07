from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeServerlessCacheSnapshotsRequest(SdkBaseModel):
    action: Literal["DescribeServerlessCacheSnapshots"] = Field(
        default="DescribeServerlessCacheSnapshots", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The identifier of serverless cache. If this parameter is specified, only snapshots associated with that specific
    serverless cache are described. Available for Valkey, Redis OSS and Serverless Memcached only."""

    serverless_cache_snapshot_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheSnapshotName")
    """The identifier of the serverless cache’s snapshot. If this parameter is specified, only this snapshot is
    described. Available for Valkey, Redis OSS and Serverless Memcached only."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    """The type of snapshot that is being described. Available for Valkey, Redis OSS and Serverless Memcached only."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional marker returned from a prior request to support pagination of results from this operation. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    max-results. Available for Valkey, Redis OSS and Serverless Memcached only."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of records to include in the response. If more records exist than the specified max-results
    value, a market is included in the response so that remaining results can be retrieved. Available for Valkey, Redis
    OSS and Serverless Memcached only.The default is 50. The Validation Constraints are a maximum of 50."""


class ActionDescribeServerlessCacheSnapshotsRequestDict(TypedDict):
    action: Literal["DescribeServerlessCacheSnapshots"]
    version: Literal["2015-02-02"]
    serverless_cache_name: NotRequired[str]
    serverless_cache_snapshot_name: NotRequired[str]
    snapshot_type: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
