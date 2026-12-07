from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_security_group import CacheSecurityGroup, CacheSecurityGroupDict


class CacheSecurityGroupMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    cache_security_groups: Optional[list[CacheSecurityGroup]] = Field(default=UNSET, alias="CacheSecurityGroups")
    """A list of cache security groups. Each element in the list contains detailed information about one group."""


class CacheSecurityGroupMessageDict(TypedDict):
    marker: NotRequired[str]
    cache_security_groups: NotRequired[list[CacheSecurityGroupDict]]
