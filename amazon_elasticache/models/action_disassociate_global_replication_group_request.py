from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDisassociateGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["DisassociateGlobalReplicationGroup"] = Field(
        default="DisassociateGlobalReplicationGroup", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the secondary cluster you wish to remove from the Global datastore"""

    replication_group_region: str = Field(alias="ReplicationGroupRegion")
    """The Amazon region of secondary cluster you wish to remove from the Global datastore"""


class ActionDisassociateGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["DisassociateGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    replication_group_id: str
    replication_group_region: str
