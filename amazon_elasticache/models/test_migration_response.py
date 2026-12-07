from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group import ReplicationGroup, ReplicationGroupDict


class TestMigrationResponse(SdkBaseModel):
    replication_group: Optional[ReplicationGroup] = Field(default=UNSET, alias="ReplicationGroup")


class TestMigrationResponseDict(TypedDict):
    replication_group: NotRequired[ReplicationGroupDict]
