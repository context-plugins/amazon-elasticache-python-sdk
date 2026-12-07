from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.node_update_initiated_by import NodeUpdateInitiatedByOrStr
from .enums.node_update_status import NodeUpdateStatusOrStr


class NodeGroupMemberUpdateStatus(SdkBaseModel):
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The cache cluster ID"""

    cache_node_id: Optional[str] = Field(default=UNSET, alias="CacheNodeId")
    """The node ID of the cache cluster"""

    node_update_status: Optional[NodeUpdateStatusOrStr] = Field(default=UNSET, alias="NodeUpdateStatus")
    """The update status of the node"""

    node_deletion_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NodeDeletionDate")
    """The deletion date of the node"""

    node_update_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NodeUpdateStartDate")
    """The start date of the update for a node"""

    node_update_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NodeUpdateEndDate")
    """The end date of the update for a node"""

    node_update_initiated_by: Optional[NodeUpdateInitiatedByOrStr] = Field(default=UNSET, alias="NodeUpdateInitiatedBy")
    """Reflects whether the update was initiated by the customer or automatically applied"""

    node_update_initiated_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NodeUpdateInitiatedDate")
    """The date when the update is triggered"""

    node_update_status_modified_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="NodeUpdateStatusModifiedDate"
    )
    """The date when the NodeUpdateStatus was last modified"""


class NodeGroupMemberUpdateStatusDict(TypedDict):
    cache_cluster_id: NotRequired[str]
    cache_node_id: NotRequired[str]
    node_update_status: NotRequired[NodeUpdateStatusOrStr]
    node_deletion_date: NotRequired[RFC3339DateTime]
    node_update_start_date: NotRequired[RFC3339DateTime]
    node_update_end_date: NotRequired[RFC3339DateTime]
    node_update_initiated_by: NotRequired[NodeUpdateInitiatedByOrStr]
    node_update_initiated_date: NotRequired[RFC3339DateTime]
    node_update_status_modified_date: NotRequired[RFC3339DateTime]
