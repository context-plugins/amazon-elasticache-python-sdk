from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionPurchaseReservedCacheNodesOfferingRequest(SdkBaseModel):
    action: Literal["PurchaseReservedCacheNodesOffering"] = Field(
        default="PurchaseReservedCacheNodesOffering", alias="Action"
    )
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    reserved_cache_nodes_offering_id: str = Field(alias="ReservedCacheNodesOfferingId")
    """The ID of the reserved cache node offering to purchase. Example: 438012d3-4052-4cc7-b2e3-8d3372e0e706"""

    reserved_cache_node_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodeId")
    """A customer-specified identifier to track this reservation. The Reserved Cache Node ID is an unique
    customer-specified identifier to track this reservation. If this parameter is not specified, ElastiCache
    automatically generates an identifier for the reservation. Example: myreservationID"""

    cache_node_count: Optional[int] = Field(default=UNSET, alias="CacheNodeCount")
    """The number of cache node instances to reserve. Default: 1"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionPurchaseReservedCacheNodesOfferingRequestDict(TypedDict):
    action: Literal["PurchaseReservedCacheNodesOffering"]
    version: Literal["2015-02-02"]
    reserved_cache_nodes_offering_id: str
    reserved_cache_node_id: NotRequired[str]
    cache_node_count: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
