from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteCacheSecurityGroupRequest(SdkBaseModel):
    action: Literal["DeleteCacheSecurityGroup"] = Field(default="DeleteCacheSecurityGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_security_group_name: str = Field(alias="CacheSecurityGroupName")
    """The name of the cache security group to delete. You cannot delete the default security group."""


class ActionDeleteCacheSecurityGroupRequestDict(TypedDict):
    action: Literal["DeleteCacheSecurityGroup"]
    version: Literal["2015-02-02"]
    cache_security_group_name: str
