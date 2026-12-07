from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_node_endpoint import CustomerNodeEndpoint, CustomerNodeEndpointDict
from .source_authentication_configuration import (
    SourceAuthenticationConfiguration,
    SourceAuthenticationConfigurationDict,
)
from .source_tls_configuration import SourceTlsConfiguration, SourceTlsConfigurationDict


class ActionPrepareMigrationRequest(SdkBaseModel):
    action: Literal["PrepareMigration"] = Field(default="PrepareMigration", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The name of the serverless cache to prepare for migration."""

    customer_node_endpoint_list: list[CustomerNodeEndpoint] = Field(alias="CustomerNodeEndpointList")
    """The list of endpoints from which to migrate data. For serverless cache migrations, the list should have only one
    element."""

    source_authentication_configuration: Optional[SourceAuthenticationConfiguration] = Field(
        default=UNSET, alias="SourceAuthenticationConfiguration"
    )
    source_tls_configuration: Optional[SourceTlsConfiguration] = Field(default=UNSET, alias="SourceTlsConfiguration")


class ActionPrepareMigrationRequestDict(TypedDict):
    action: Literal["PrepareMigration"]
    version: Literal["2015-02-02"]
    serverless_cache_name: str
    customer_node_endpoint_list: list[CustomerNodeEndpointDict]
    source_authentication_configuration: NotRequired[SourceAuthenticationConfigurationDict]
    source_tls_configuration: NotRequired[SourceTlsConfigurationDict]
