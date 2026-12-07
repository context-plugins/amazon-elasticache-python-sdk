from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_security_group import CacheSecurityGroup, CacheSecurityGroupDict


class CreateCacheSecurityGroupResult(SdkBaseModel):
    cache_security_group: Optional[CacheSecurityGroup] = Field(default=UNSET, alias="CacheSecurityGroup")


class CreateCacheSecurityGroupResultDict(TypedDict):
    cache_security_group: NotRequired[CacheSecurityGroupDict]
