from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["ModifyGlobalReplicationGroup"] = Field(default="ModifyGlobalReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """This parameter causes the modifications in this request and any pending modifications to be applied,
    asynchronously and as soon as possible. Modifications to Global Replication Groups cannot be requested to be applied
    in PreferredMaintenceWindow."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """A valid cache node type that you want to scale this Global datastore to."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Modifies the engine listed in a global replication group message. The options are valkey, memcached or redis."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The upgraded version of the cache engine to be run on the clusters in the Global datastore."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group to use with the Global datastore. It must be compatible with the major
    engine version used by the Global datastore."""

    global_replication_group_description: Optional[str] = Field(
        default=UNSET, alias="GlobalReplicationGroupDescription"
    )
    """A description of the Global datastore"""

    automatic_failover_enabled: Optional[bool] = Field(default=UNSET, alias="AutomaticFailoverEnabled")
    """Determines whether a read replica is automatically promoted to read/write primary if the existing primary
    encounters a failure."""


class ActionModifyGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["ModifyGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    apply_immediately: bool
    cache_node_type: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    cache_parameter_group_name: NotRequired[str]
    global_replication_group_description: NotRequired[str]
    automatic_failover_enabled: NotRequired[bool]
