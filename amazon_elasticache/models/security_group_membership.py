from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupMembership(SdkBaseModel):
    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The identifier of the cache security group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the cache security group membership. The status changes whenever a cache security group is
    modified, or when the cache security groups assigned to a cluster are modified."""


class SecurityGroupMembershipDict(TypedDict):
    security_group_id: NotRequired[str]
    status: NotRequired[str]
