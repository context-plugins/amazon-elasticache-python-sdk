from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_cache_node import ReservedCacheNode, ReservedCacheNodeDict


class ReservedCacheNodeMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    reserved_cache_nodes: Optional[list[ReservedCacheNode]] = Field(default=UNSET, alias="ReservedCacheNodes")
    """A list of reserved cache nodes. Each element in the list contains detailed information about one node."""


class ReservedCacheNodeMessageDict(TypedDict):
    marker: NotRequired[str]
    reserved_cache_nodes: NotRequired[list[ReservedCacheNodeDict]]
