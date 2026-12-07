from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FailoverGlobalReplicationGroupMessage(SdkBaseModel):
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    primary_region: str = Field(alias="PrimaryRegion")
    """The Amazon region of the primary cluster of the Global datastore"""

    primary_replication_group_id: str = Field(alias="PrimaryReplicationGroupId")
    """The name of the primary replication group"""


class FailoverGlobalReplicationGroupMessageDict(TypedDict):
    global_replication_group_id: str
    primary_region: str
    primary_replication_group_id: str
