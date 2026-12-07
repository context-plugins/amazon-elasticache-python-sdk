from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_group import ReplicationGroup, ReplicationGroupDict
from .serverless_cache import ServerlessCache, ServerlessCacheDict


class StartMigrationResponse(SdkBaseModel):
    replication_group: Optional[ReplicationGroup] = Field(default=UNSET, alias="ReplicationGroup")
    serverless_cache: Optional[ServerlessCache] = Field(default=UNSET, alias="ServerlessCache")


class StartMigrationResponseDict(TypedDict):
    replication_group: NotRequired[ReplicationGroupDict]
    serverless_cache: NotRequired[ServerlessCacheDict]
