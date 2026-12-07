from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteCacheParameterGroupRequest(SdkBaseModel):
    action: Literal["DeleteCacheParameterGroup"] = Field(default="DeleteCacheParameterGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of the cache parameter group to delete. The specified cache security group must not be associated with
    any clusters."""


class ActionDeleteCacheParameterGroupRequestDict(TypedDict):
    action: Literal["DeleteCacheParameterGroup"]
    version: Literal["2015-02-02"]
    cache_parameter_group_name: str
