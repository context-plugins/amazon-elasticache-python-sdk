from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnprocessedUpdateAction(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The replication group ID"""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The ID of the cache cluster"""

    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    error_type: Optional[str] = Field(default=UNSET, alias="ErrorType")
    """The error type for requests that are not processed"""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message that describes the reason the request was not processed"""


class UnprocessedUpdateActionDict(TypedDict):
    replication_group_id: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    service_update_name: NotRequired[str]
    error_type: NotRequired[str]
    error_message: NotRequired[str]
