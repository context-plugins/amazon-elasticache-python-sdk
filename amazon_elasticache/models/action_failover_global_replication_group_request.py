from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionFailoverGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["FailoverGlobalReplicationGroup"] = Field(default="FailoverGlobalReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    primary_region: str = Field(alias="PrimaryRegion")
    """The Amazon region of the primary cluster of the Global datastore"""

    primary_replication_group_id: str = Field(alias="PrimaryReplicationGroupId")
    """The name of the primary replication group"""


class ActionFailoverGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["FailoverGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    primary_region: str
    primary_replication_group_id: str
