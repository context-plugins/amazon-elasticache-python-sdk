from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_subnet_group import CacheSubnetGroup, CacheSubnetGroupDict


class CacheSubnetGroupMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    cache_subnet_groups: Optional[list[CacheSubnetGroup]] = Field(default=UNSET, alias="CacheSubnetGroups")
    """A list of cache subnet groups. Each element in the list contains detailed information about one group."""


class CacheSubnetGroupMessageDict(TypedDict):
    marker: NotRequired[str]
    cache_subnet_groups: NotRequired[list[CacheSubnetGroupDict]]
