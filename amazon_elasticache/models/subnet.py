from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict
from .enums.supported_network_type import SupportedNetworkTypeOrStr
from .subnet_outpost import SubnetOutpost, SubnetOutpostDict


class Subnet(SdkBaseModel):
    subnet_identifier: Optional[str] = Field(default=UNSET, alias="SubnetIdentifier")
    """The unique identifier for the subnet."""

    subnet_availability_zone: Optional[AvailabilityZone] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    subnet_outpost: Optional[SubnetOutpost] = Field(default=UNSET, alias="SubnetOutpost")
    supported_network_types: Optional[list[SupportedNetworkTypeOrStr]] = Field(
        default=UNSET, alias="SupportedNetworkTypes"
    )
    """Either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine
    version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the Nitro system."""


class SubnetDict(TypedDict):
    subnet_identifier: NotRequired[str]
    subnet_availability_zone: NotRequired[AvailabilityZoneDict]
    subnet_outpost: NotRequired[SubnetOutpostDict]
    supported_network_types: NotRequired[list[SupportedNetworkTypeOrStr]]
