from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_security_group import Ec2SecurityGroup, Ec2SecurityGroupDict


class CacheSecurityGroup(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon account ID of the cache security group owner."""

    cache_security_group_name: Optional[str] = Field(default=UNSET, alias="CacheSecurityGroupName")
    """The name of the cache security group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the cache security group."""

    ec2_security_groups: Optional[list[Ec2SecurityGroup]] = Field(default=UNSET, alias="EC2SecurityGroups")
    """A list of Amazon EC2 security groups that are associated with this cache security group."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN of the cache security group,"""


class CacheSecurityGroupDict(TypedDict):
    owner_id: NotRequired[str]
    cache_security_group_name: NotRequired[str]
    description: NotRequired[str]
    ec2_security_groups: NotRequired[list[Ec2SecurityGroupDict]]
    arn: NotRequired[str]
