from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_network_type import SupportedNetworkTypeOrStr
from .subnet import Subnet, SubnetDict


class CacheSubnetGroup(SdkBaseModel):
    cache_subnet_group_name: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupName")
    """The name of the cache subnet group."""

    cache_subnet_group_description: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupDescription")
    """The description of the cache subnet group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The Amazon Virtual Private Cloud identifier (VPC ID) of the cache subnet group."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """A list of subnets associated with the cache subnet group."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the cache subnet group."""

    supported_network_types: Optional[list[SupportedNetworkTypeOrStr]] = Field(
        default=UNSET, alias="SupportedNetworkTypes"
    )
    """Either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS engine
    version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the Nitro system."""


class CacheSubnetGroupDict(TypedDict):
    cache_subnet_group_name: NotRequired[str]
    cache_subnet_group_description: NotRequired[str]
    vpc_id: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
    arn: NotRequired[str]
    supported_network_types: NotRequired[list[SupportedNetworkTypeOrStr]]
