from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCacheParameterGroupMessage(SdkBaseModel):
    cache_parameter_group_name: str = Field(alias="CacheParameterGroupName")
    """The name of the cache parameter group to delete. The specified cache security group must not be associated with
    any clusters."""


class DeleteCacheParameterGroupMessageDict(TypedDict):
    cache_parameter_group_name: str
