from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_cache_snapshot import ServerlessCacheSnapshot, ServerlessCacheSnapshotDict


class DescribeServerlessCacheSnapshotsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional marker returned from a prior request to support pagination of results from this operation. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    max-results. Available for Valkey, Redis OSS and Serverless Memcached only."""

    serverless_cache_snapshots: Optional[list[ServerlessCacheSnapshot]] = Field(
        default=UNSET, alias="ServerlessCacheSnapshots"
    )
    """The serverless caches snapshots associated with a given description request. Available for Valkey, Redis OSS and
    Serverless Memcached only."""


class DescribeServerlessCacheSnapshotsResponseDict(TypedDict):
    next_token: NotRequired[str]
    serverless_cache_snapshots: NotRequired[list[ServerlessCacheSnapshotDict]]
