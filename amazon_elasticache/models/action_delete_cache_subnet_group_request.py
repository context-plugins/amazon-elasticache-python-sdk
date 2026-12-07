from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteCacheSubnetGroupRequest(SdkBaseModel):
    action: Literal["DeleteCacheSubnetGroup"] = Field(default="DeleteCacheSubnetGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_subnet_group_name: str = Field(alias="CacheSubnetGroupName")
    """The name of the cache subnet group to delete. Constraints: Must contain no more than 255 alphanumeric characters
    or hyphens."""


class ActionDeleteCacheSubnetGroupRequestDict(TypedDict):
    action: Literal["DeleteCacheSubnetGroup"]
    version: Literal["2015-02-02"]
    cache_subnet_group_name: str
