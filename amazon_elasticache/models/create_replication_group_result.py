from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group import ReplicationGroup, ReplicationGroupDict


class CreateReplicationGroupResult(SdkBaseModel):
    replication_group: Optional[ReplicationGroup] = Field(default=UNSET, alias="ReplicationGroup")


class CreateReplicationGroupResultDict(TypedDict):
    replication_group: NotRequired[ReplicationGroupDict]
