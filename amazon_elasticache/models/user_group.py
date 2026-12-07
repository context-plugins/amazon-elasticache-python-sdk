from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_group_pending_changes import UserGroupPendingChanges, UserGroupPendingChangesDict


class UserGroup(SdkBaseModel):
    user_group_id: Optional[str] = Field(default=UNSET, alias="UserGroupId")
    """The ID of the user group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Indicates user group status. Can be "creating", "active", "modifying", "deleting"."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The options are valkey or redis."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """The list of user IDs that belong to the user group."""

    minimum_engine_version: Optional[str] = Field(default=UNSET, alias="MinimumEngineVersion")
    """The minimum engine version required, which is Redis OSS 6.0"""

    pending_changes: Optional[UserGroupPendingChanges] = Field(default=UNSET, alias="PendingChanges")
    replication_groups: Optional[list[str]] = Field(default=UNSET, alias="ReplicationGroups")
    """A list of replication groups that the user group can access."""

    serverless_caches: Optional[list[str]] = Field(default=UNSET, alias="ServerlessCaches")
    """Indicates which serverless caches the specified user group is associated with. Available for Valkey, Redis OSS
    and Serverless Memcached only."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The Amazon Resource Name (ARN) of the user group."""


class UserGroupDict(TypedDict):
    user_group_id: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    user_ids: NotRequired[list[str]]
    minimum_engine_version: NotRequired[str]
    pending_changes: NotRequired[UserGroupPendingChangesDict]
    replication_groups: NotRequired[list[str]]
    serverless_caches: NotRequired[list[str]]
    arn: NotRequired[str]
