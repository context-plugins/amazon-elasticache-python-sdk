from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionBatchApplyUpdateActionRequest(SdkBaseModel):
    action: Literal["BatchApplyUpdateAction"] = Field(default="BatchApplyUpdateAction", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_ids: Optional[list[str]] = Field(default=UNSET, alias="ReplicationGroupIds")
    """The replication group IDs"""

    cache_cluster_ids: Optional[list[str]] = Field(default=UNSET, alias="CacheClusterIds")
    """The cache cluster IDs"""

    service_update_name: str = Field(alias="ServiceUpdateName")
    """The unique ID of the service update"""


class ActionBatchApplyUpdateActionRequestDict(TypedDict):
    action: Literal["BatchApplyUpdateAction"]
    version: Literal["2015-02-02"]
    replication_group_ids: NotRequired[list[str]]
    cache_cluster_ids: NotRequired[list[str]]
    service_update_name: str
