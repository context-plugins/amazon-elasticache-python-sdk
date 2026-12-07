from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_node_group import GlobalNodeGroup, GlobalNodeGroupDict
from .global_replication_group_member import GlobalReplicationGroupMember, GlobalReplicationGroupMemberDict


class GlobalReplicationGroup(SdkBaseModel):
    global_replication_group_id: Optional[str] = Field(default=UNSET, alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    global_replication_group_description: Optional[str] = Field(
        default=UNSET, alias="GlobalReplicationGroupDescription"
    )
    """The optional description of the Global datastore"""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the Global datastore"""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type of the Global datastore"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The ElastiCache engine. For Valkey or Redis OSS only."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The ElastiCache engine version."""

    members: Optional[list[GlobalReplicationGroupMember]] = Field(default=UNSET, alias="Members")
    """The replication groups that comprise the Global datastore."""

    cluster_enabled: Optional[bool] = Field(default=UNSET, alias="ClusterEnabled")
    """A flag that indicates whether the Global datastore is cluster enabled."""

    global_node_groups: Optional[list[GlobalNodeGroup]] = Field(default=UNSET, alias="GlobalNodeGroups")
    """Indicates the slot configuration and global identifier for each slice group."""

    auth_token_enabled: Optional[bool] = Field(default=UNSET, alias="AuthTokenEnabled")
    """A flag that enables using an AuthToken (password) when issuing Valkey or Redis OSS commands. Default: false"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true. Required: Only available when creating a replication
    group in an Amazon VPC using Redis OSS version 3.2.6, 4.x or later."""

    at_rest_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="AtRestEncryptionEnabled")
    """A flag that enables encryption at rest when set to true. You cannot modify the value of AtRestEncryptionEnabled
    after the replication group is created. To enable encryption at rest on a replication group you must set
    AtRestEncryptionEnabled to true when you create the replication group. Required: Only available when creating a
    replication group in an Amazon VPC using Redis OSS version 3.2.6, 4.x or later."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the global replication group."""


class GlobalReplicationGroupDict(TypedDict):
    global_replication_group_id: NotRequired[str]
    global_replication_group_description: NotRequired[str]
    status: NotRequired[str]
    cache_node_type: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    members: NotRequired[list[GlobalReplicationGroupMemberDict]]
    cluster_enabled: NotRequired[bool]
    global_node_groups: NotRequired[list[GlobalNodeGroupDict]]
    auth_token_enabled: NotRequired[bool]
    transit_encryption_enabled: NotRequired[bool]
    at_rest_encryption_enabled: NotRequired[bool]
    arn: NotRequired[str]
