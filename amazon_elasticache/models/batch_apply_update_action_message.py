from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchApplyUpdateActionMessage(SdkBaseModel):
    replication_group_ids: Optional[list[str]] = Field(default=UNSET, alias="ReplicationGroupIds")
    """The replication group IDs"""

    cache_cluster_ids: Optional[list[str]] = Field(default=UNSET, alias="CacheClusterIds")
    """The cache cluster IDs"""

    service_update_name: str = Field(alias="ServiceUpdateName")
    """The unique ID of the service update"""


class BatchApplyUpdateActionMessageDict(TypedDict):
    replication_group_ids: NotRequired[list[str]]
    cache_cluster_ids: NotRequired[list[str]]
    service_update_name: str
