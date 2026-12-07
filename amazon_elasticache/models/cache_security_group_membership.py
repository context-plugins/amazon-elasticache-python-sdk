from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheSecurityGroupMembership(SdkBaseModel):
    cache_security_group_name: Optional[str] = Field(default=UNSET, alias="CacheSecurityGroupName")
    """The name of the cache security group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The membership status in the cache security group. The status changes when a cache security group is modified, or
    when the cache security groups assigned to a cluster are modified."""


class CacheSecurityGroupMembershipDict(TypedDict):
    cache_security_group_name: NotRequired[str]
    status: NotRequired[str]
