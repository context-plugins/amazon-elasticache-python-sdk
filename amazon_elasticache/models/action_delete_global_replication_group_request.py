from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["DeleteGlobalReplicationGroup"] = Field(default="DeleteGlobalReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    retain_primary_replication_group: bool = Field(alias="RetainPrimaryReplicationGroup")
    """The primary replication group is retained as a standalone replication group."""


class ActionDeleteGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["DeleteGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    retain_primary_replication_group: bool
