from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RevokeCacheSecurityGroupIngressMessage(SdkBaseModel):
    cache_security_group_name: str = Field(alias="CacheSecurityGroupName")
    """The name of the cache security group to revoke ingress from."""

    ec2_security_group_name: str = Field(alias="EC2SecurityGroupName")
    """The name of the Amazon EC2 security group to revoke access from."""

    ec2_security_group_owner_id: str = Field(alias="EC2SecurityGroupOwnerId")
    """The Amazon account number of the Amazon EC2 security group owner. Note that this is not the same thing as an
    Amazon access key ID - you must provide a valid Amazon account number for this parameter."""


class RevokeCacheSecurityGroupIngressMessageDict(TypedDict):
    cache_security_group_name: str
    ec2_security_group_name: str
    ec2_security_group_owner_id: str
