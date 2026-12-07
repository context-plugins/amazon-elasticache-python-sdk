from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGlobalReplicationGroupMessage(SdkBaseModel):
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    retain_primary_replication_group: bool = Field(alias="RetainPrimaryReplicationGroup")
    """The primary replication group is retained as a standalone replication group."""


class DeleteGlobalReplicationGroupMessageDict(TypedDict):
    global_replication_group_id: str
    retain_primary_replication_group: bool
