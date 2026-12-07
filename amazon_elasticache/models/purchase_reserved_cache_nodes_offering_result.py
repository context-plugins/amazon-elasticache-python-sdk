from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_cache_node import ReservedCacheNode, ReservedCacheNodeDict


class PurchaseReservedCacheNodesOfferingResult(SdkBaseModel):
    reserved_cache_node: Optional[ReservedCacheNode] = Field(default=UNSET, alias="ReservedCacheNode")


class PurchaseReservedCacheNodesOfferingResultDict(TypedDict):
    reserved_cache_node: NotRequired[ReservedCacheNodeDict]
