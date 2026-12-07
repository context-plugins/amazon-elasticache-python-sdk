from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2SecurityGroup(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the Amazon EC2 security group."""

    ec2_security_group_name: Optional[str] = Field(default=UNSET, alias="EC2SecurityGroupName")
    """The name of the Amazon EC2 security group."""

    ec2_security_group_owner_id: Optional[str] = Field(default=UNSET, alias="EC2SecurityGroupOwnerId")
    """The Amazon account ID of the Amazon EC2 security group owner."""


class Ec2SecurityGroupDict(TypedDict):
    status: NotRequired[str]
    ec2_security_group_name: NotRequired[str]
    ec2_security_group_owner_id: NotRequired[str]
