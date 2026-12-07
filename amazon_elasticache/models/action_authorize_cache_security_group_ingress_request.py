from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAuthorizeCacheSecurityGroupIngressRequest(SdkBaseModel):
    action: Literal["AuthorizeCacheSecurityGroupIngress"] = Field(
        default="AuthorizeCacheSecurityGroupIngress", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_security_group_name: str = Field(alias="CacheSecurityGroupName")
    """The cache security group that allows network ingress."""

    ec2_security_group_name: str = Field(alias="EC2SecurityGroupName")
    """The Amazon EC2 security group to be authorized for ingress to the cache security group."""

    ec2_security_group_owner_id: str = Field(alias="EC2SecurityGroupOwnerId")
    """The Amazon account number of the Amazon EC2 security group owner. Note that this is not the same thing as an
    Amazon access key ID - you must provide a valid Amazon account number for this parameter."""


class ActionAuthorizeCacheSecurityGroupIngressRequestDict(TypedDict):
    action: Literal["AuthorizeCacheSecurityGroupIngress"]
    version: Literal["2015-02-02"]
    cache_security_group_name: str
    ec2_security_group_name: str
    ec2_security_group_owner_id: str
