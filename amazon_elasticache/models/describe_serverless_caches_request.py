from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeServerlessCachesRequest(SdkBaseModel):
    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The identifier for the serverless cache. If this parameter is specified, only information about that specific
    serverless cache is returned. Default: NULL"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of records in the response. If more records exist than the specified max-records value, the
    next token is included in the response so that remaining results can be retrieved. The default is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional marker returned from a prior request to support pagination of results from this operation. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxResults."""


class DescribeServerlessCachesRequestDict(TypedDict):
    serverless_cache_name: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
