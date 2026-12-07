from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_subnet_group import CacheSubnetGroup, CacheSubnetGroupDict


class ModifyCacheSubnetGroupResult(SdkBaseModel):
    cache_subnet_group: Optional[CacheSubnetGroup] = Field(default=UNSET, alias="CacheSubnetGroup")


class ModifyCacheSubnetGroupResultDict(TypedDict):
    cache_subnet_group: NotRequired[CacheSubnetGroupDict]
