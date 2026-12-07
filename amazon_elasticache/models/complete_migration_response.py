from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group_amazon_elasti_cache_operations_api import (
    ReplicationGroupAmazonElastiCacheOperationsApi,
    ReplicationGroupAmazonElastiCacheOperationsApiDict,
)
from .serverless_cache import ServerlessCache, ServerlessCacheDict


class CompleteMigrationResponse(SdkBaseModel):
    replication_group: Optional[ReplicationGroupAmazonElastiCacheOperationsApi] = Field(
        default=UNSET, alias="ReplicationGroup"
    )
    serverless_cache: Optional[ServerlessCache] = Field(default=UNSET, alias="ServerlessCache")


class CompleteMigrationResponseDict(TypedDict):
    replication_group: NotRequired[ReplicationGroupAmazonElastiCacheOperationsApiDict]
    serverless_cache: NotRequired[ServerlessCacheDict]
