from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCompleteMigrationRequest(SdkBaseModel):
    action: Literal["CompleteMigration"] = Field(default="CompleteMigration", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The ID of the replication group to which data is being migrated."""

    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The name of the serverless cache to which data is being migrated."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the migration to stop without ensuring that data is in sync. It is recommended to use this option only to
    abort the migration and not recommended when application wants to continue migration to ElastiCache."""


class ActionCompleteMigrationRequestDict(TypedDict):
    action: Literal["CompleteMigration"]
    version: Literal["2015-02-02"]
    replication_group_id: NotRequired[str]
    serverless_cache_name: NotRequired[str]
    force: NotRequired[bool]
