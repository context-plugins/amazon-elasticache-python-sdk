from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateGlobalReplicationGroupMessage(SdkBaseModel):
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the secondary cluster you wish to remove from the Global datastore"""

    replication_group_region: str = Field(alias="ReplicationGroupRegion")
    """The Amazon region of secondary cluster you wish to remove from the Global datastore"""


class DisassociateGlobalReplicationGroupMessageDict(TypedDict):
    global_replication_group_id: str
    replication_group_id: str
    replication_group_region: str
