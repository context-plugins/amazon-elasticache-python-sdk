from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_node_endpoint import CustomerNodeEndpoint, CustomerNodeEndpointDict


class ActionStartMigrationRequest(SdkBaseModel):
    action: Literal["StartMigration"] = Field(default="StartMigration", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The name of the serverless cache to which data is being migrated."""

    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The ID of the replication group to which data should be migrated."""

    customer_node_endpoint_list: Optional[list[CustomerNodeEndpoint]] = Field(
        default=UNSET, alias="CustomerNodeEndpointList"
    )
    """The list of endpoints from which to migrate data. For Valkey or Redis OSS (cluster mode disabled), the list
    should have only one element. For serverless cache migrations, ElastiCache uses the endpoint that you provided in
    PrepareMigration."""

    auto_cutover: Optional[bool] = Field(default=UNSET, alias="AutoCutover")
    """Specifies whether ElastiCache automatically attempts to complete the migration after data sync is established."""

    clear_target_cache_data: Optional[bool] = Field(default=UNSET, alias="ClearTargetCacheData")
    """Specifies whether ElastiCache deletes existing data in the serverless cache before migration begins. After
    StopMigration, StartMigration requires this option to restart the data sync."""


class ActionStartMigrationRequestDict(TypedDict):
    action: Literal["StartMigration"]
    version: Literal["2015-02-02"]
    serverless_cache_name: NotRequired[str]
    replication_group_id: NotRequired[str]
    customer_node_endpoint_list: NotRequired[list[CustomerNodeEndpointDict]]
    auto_cutover: NotRequired[bool]
    clear_target_cache_data: NotRequired[bool]
