from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalReplicationGroupInfo(SdkBaseModel):
    global_replication_group_id: Optional[str] = Field(default=UNSET, alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    global_replication_group_member_role: Optional[str] = Field(default=UNSET, alias="GlobalReplicationGroupMemberRole")
    """The role of the replication group in a Global datastore. Can be primary or secondary."""


class GlobalReplicationGroupInfoDict(TypedDict):
    global_replication_group_id: NotRequired[str]
    global_replication_group_member_role: NotRequired[str]
