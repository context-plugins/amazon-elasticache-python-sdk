from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_cache_amazon_elasti_cache_serverless_cache_api import (
    ServerlessCacheAmazonElastiCacheServerlessCacheApi,
    ServerlessCacheAmazonElastiCacheServerlessCacheApiDict,
)


class CreateServerlessCacheResponse(SdkBaseModel):
    serverless_cache: Optional[ServerlessCacheAmazonElastiCacheServerlessCacheApi] = Field(
        default=UNSET, alias="ServerlessCache"
    )


class CreateServerlessCacheResponseDict(TypedDict):
    serverless_cache: NotRequired[ServerlessCacheAmazonElastiCacheServerlessCacheApiDict]
