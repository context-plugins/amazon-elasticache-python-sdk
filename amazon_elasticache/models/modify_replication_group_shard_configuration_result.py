from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group_amazon_elasti_cache_operations_api import (
    ReplicationGroupAmazonElastiCacheOperationsApi,
    ReplicationGroupAmazonElastiCacheOperationsApiDict,
)


class ModifyReplicationGroupShardConfigurationResult(SdkBaseModel):
    replication_group: Optional[ReplicationGroupAmazonElastiCacheOperationsApi] = Field(
        default=UNSET, alias="ReplicationGroup"
    )


class ModifyReplicationGroupShardConfigurationResultDict(TypedDict):
    replication_group: NotRequired[ReplicationGroupAmazonElastiCacheOperationsApiDict]
