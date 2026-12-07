from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node_group_member_update_status import NodeGroupMemberUpdateStatus, NodeGroupMemberUpdateStatusDict


class NodeGroupUpdateStatus(SdkBaseModel):
    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """The ID of the node group"""

    node_group_member_update_status: Optional[list[NodeGroupMemberUpdateStatus]] = Field(
        default=UNSET, alias="NodeGroupMemberUpdateStatus"
    )
    """The status of the service update on the node group member"""


class NodeGroupUpdateStatusDict(TypedDict):
    node_group_id: NotRequired[str]
    node_group_member_update_status: NotRequired[list[NodeGroupMemberUpdateStatusDict]]
