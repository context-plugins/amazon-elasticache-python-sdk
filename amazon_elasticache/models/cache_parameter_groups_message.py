from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_parameter_group import CacheParameterGroup, CacheParameterGroupDict


class CacheParameterGroupsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    cache_parameter_groups: Optional[list[CacheParameterGroup]] = Field(default=UNSET, alias="CacheParameterGroups")
    """A list of cache parameter groups. Each element in the list contains detailed information about one cache
    parameter group."""


class CacheParameterGroupsMessageDict(TypedDict):
    marker: NotRequired[str]
    cache_parameter_groups: NotRequired[list[CacheParameterGroupDict]]
