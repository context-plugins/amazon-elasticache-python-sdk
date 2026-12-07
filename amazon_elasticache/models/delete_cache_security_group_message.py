from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCacheSecurityGroupMessage(SdkBaseModel):
    cache_security_group_name: str = Field(alias="CacheSecurityGroupName")
    """The name of the cache security group to delete. You cannot delete the default security group."""


class DeleteCacheSecurityGroupMessageDict(TypedDict):
    cache_security_group_name: str
