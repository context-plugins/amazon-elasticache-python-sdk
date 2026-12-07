from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_parameter_group import CacheParameterGroup, CacheParameterGroupDict


class CreateCacheParameterGroupResult(SdkBaseModel):
    cache_parameter_group: Optional[CacheParameterGroup] = Field(default=UNSET, alias="CacheParameterGroup")


class CreateCacheParameterGroupResultDict(TypedDict):
    cache_parameter_group: NotRequired[CacheParameterGroupDict]
