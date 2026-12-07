from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_cache_nodes_offering import ReservedCacheNodesOffering, ReservedCacheNodesOfferingDict


class ReservedCacheNodesOfferingMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Provides an identifier to allow retrieval of paginated results."""

    reserved_cache_nodes_offerings: Optional[list[ReservedCacheNodesOffering]] = Field(
        default=UNSET, alias="ReservedCacheNodesOfferings"
    )
    """A list of reserved cache node offerings. Each element in the list contains detailed information about one
    offering."""


class ReservedCacheNodesOfferingMessageDict(TypedDict):
    marker: NotRequired[str]
    reserved_cache_nodes_offerings: NotRequired[list[ReservedCacheNodesOfferingDict]]
