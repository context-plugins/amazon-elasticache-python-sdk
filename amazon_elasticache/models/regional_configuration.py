from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resharding_configuration import ReshardingConfiguration, ReshardingConfigurationDict


class RegionalConfiguration(SdkBaseModel):
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The name of the secondary cluster"""

    replication_group_region: str = Field(alias="ReplicationGroupRegion")
    """The Amazon region where the cluster is stored"""

    resharding_configuration: list[ReshardingConfiguration] = Field(alias="ReshardingConfiguration")
    """A list of PreferredAvailabilityZones objects that specifies the configuration of a node group in the resharded
    cluster."""


class RegionalConfigurationDict(TypedDict):
    replication_group_id: str
    replication_group_region: str
    resharding_configuration: list[ReshardingConfigurationDict]
