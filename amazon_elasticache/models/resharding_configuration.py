from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReshardingConfiguration(SdkBaseModel):
    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """Either the ElastiCache supplied 4-digit id or a user supplied id for the node group these configuration values
    apply to."""

    preferred_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="PreferredAvailabilityZones")
    """A list of preferred availability zones for the nodes in this cluster."""


class ReshardingConfigurationDict(TypedDict):
    node_group_id: NotRequired[str]
    preferred_availability_zones: NotRequired[list[str]]
