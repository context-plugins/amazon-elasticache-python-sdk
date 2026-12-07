from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .regional_configuration import RegionalConfiguration, RegionalConfigurationDict


class ActionIncreaseNodeGroupsInGlobalReplicationGroupRequest(SdkBaseModel):
    action: Literal["IncreaseNodeGroupsInGlobalReplicationGroup"] = Field(
        default="IncreaseNodeGroupsInGlobalReplicationGroup", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    global_replication_group_id: str = Field(alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    node_group_count: int = Field(alias="NodeGroupCount")
    """Total number of node groups you want"""

    regional_configurations: Optional[list[RegionalConfiguration]] = Field(
        default=UNSET, alias="RegionalConfigurations"
    )
    """Describes the replication group IDs, the Amazon regions where they are stored and the shard configuration for
    each that comprise the Global datastore"""

    apply_immediately: bool = Field(alias="ApplyImmediately")
    """Indicates that the process begins immediately. At present, the only permitted value for this parameter is
    true."""


class ActionIncreaseNodeGroupsInGlobalReplicationGroupRequestDict(TypedDict):
    action: Literal["IncreaseNodeGroupsInGlobalReplicationGroup"]
    version: Literal["2015-02-02"]
    global_replication_group_id: str
    node_group_count: int
    regional_configurations: NotRequired[list[RegionalConfigurationDict]]
    apply_immediately: bool
