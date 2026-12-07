from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_cache_amazon_elasti_cache_serverless_cache_api import (
    ServerlessCacheAmazonElastiCacheServerlessCacheApi,
    ServerlessCacheAmazonElastiCacheServerlessCacheApiDict,
)


class DescribeServerlessCachesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An optional marker returned from a prior request to support pagination of results from this operation. If this
    parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxResults."""

    serverless_caches: Optional[list[ServerlessCacheAmazonElastiCacheServerlessCacheApi]] = Field(
        default=UNSET, alias="ServerlessCaches"
    )
    """The serverless caches associated with a given description request."""


class DescribeServerlessCachesResponseDict(TypedDict):
    next_token: NotRequired[str]
    serverless_caches: NotRequired[list[ServerlessCacheAmazonElastiCacheServerlessCacheApiDict]]
