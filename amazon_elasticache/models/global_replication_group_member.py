from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.automatic_failover_amazon_elasti_cache_global_replication_group_api import (
    AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApiOrStr,
)


class GlobalReplicationGroupMember(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The replication group id of the Global datastore member."""

    replication_group_region: Optional[str] = Field(default=UNSET, alias="ReplicationGroupRegion")
    """The Amazon region of the Global datastore member."""

    role: Optional[str] = Field(default=UNSET, alias="Role")
    """Indicates the role of the replication group, primary or secondary."""

    automatic_failover: Optional[AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApiOrStr] = Field(
        default=UNSET, alias="AutomaticFailover"
    )
    """Indicates whether automatic failover is enabled for the replication group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the membership of the replication group."""


class GlobalReplicationGroupMemberDict(TypedDict):
    replication_group_id: NotRequired[str]
    replication_group_region: NotRequired[str]
    role: NotRequired[str]
    automatic_failover: NotRequired[AutomaticFailoverAmazonElastiCacheGlobalReplicationGroupApiOrStr]
    status: NotRequired[str]
