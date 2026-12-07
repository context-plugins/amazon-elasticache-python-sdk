from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_action_status_processed_update_action import UpdateActionStatusProcessedUpdateActionOrStr


class ProcessedUpdateAction(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The ID of the replication group"""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The ID of the cache cluster"""

    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    update_action_status: Optional[UpdateActionStatusProcessedUpdateActionOrStr] = Field(
        default=UNSET, alias="UpdateActionStatus"
    )
    """The status of the update action on the Valkey or Redis OSS cluster"""


class ProcessedUpdateActionDict(TypedDict):
    replication_group_id: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    service_update_name: NotRequired[str]
    update_action_status: NotRequired[UpdateActionStatusProcessedUpdateActionOrStr]
