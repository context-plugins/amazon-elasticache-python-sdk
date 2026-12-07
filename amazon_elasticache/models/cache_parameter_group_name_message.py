from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CacheParameterGroupNameMessage(SdkBaseModel):
    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group."""


class CacheParameterGroupNameMessageDict(TypedDict):
    cache_parameter_group_name: NotRequired[str]
