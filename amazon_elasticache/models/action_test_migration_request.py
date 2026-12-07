from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .customer_node_endpoint import CustomerNodeEndpoint, CustomerNodeEndpointDict


class ActionTestMigrationRequest(SdkBaseModel):
    action: Literal["TestMigration"] = Field(default="TestMigration", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The ID of the replication group to which data is to be migrated."""

    customer_node_endpoint_list: list[CustomerNodeEndpoint] = Field(alias="CustomerNodeEndpointList")
    """List of endpoints from which data should be migrated. List should have only one element."""


class ActionTestMigrationRequestDict(TypedDict):
    action: Literal["TestMigration"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    customer_node_endpoint_list: list[CustomerNodeEndpointDict]
