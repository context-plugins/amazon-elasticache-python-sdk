from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedCacheNode(SdkBaseModel):
    reserved_cache_node_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodeId")
    """The unique identifier for the reservation."""

    reserved_cache_nodes_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodesOfferingId")
    """The offering identifier."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type for the reserved cache nodes. The following node types are supported by ElastiCache.
    Generally speaking, the current generation types provide more memory and computational power at lower cost when
    compared to their equivalent previous generation counterparts. General purpose: Current generation: M7g node types:
    cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge, cache.m7g.12xlarge,
    cache.m7g.16xlarge For region availability, see Supported Node Types M6g node types (available only for Redis OSS
    engine version 5.0.6 onward and for Memca"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time the reservation started."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the reservation in seconds."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The fixed price charged for this reserved cache node."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The hourly price charged for this reserved cache node."""

    cache_node_count: Optional[int] = Field(default=UNSET, alias="CacheNodeCount")
    """The number of cache nodes that have been reserved."""

    product_description: Optional[str] = Field(default=UNSET, alias="ProductDescription")
    """The description of the reserved cache node."""

    offering_type: Optional[str] = Field(default=UNSET, alias="OfferingType")
    """The offering type of this reserved cache node."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the reserved cache node."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring price charged to run this reserved cache node."""

    reservation_arn: Optional[str] = Field(default=UNSET, alias="ReservationARN")
    """The Amazon Resource Name (ARN) of the reserved cache node. Example:
    arn:aws:elasticache:us-east-1:123456789012:reserved-instance:ri-2017-03-27-08-33-25-582"""


class ReservedCacheNodeDict(TypedDict):
    reserved_cache_node_id: NotRequired[str]
    reserved_cache_nodes_offering_id: NotRequired[str]
    cache_node_type: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    cache_node_count: NotRequired[int]
    product_description: NotRequired[str]
    offering_type: NotRequired[str]
    state: NotRequired[str]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
    reservation_arn: NotRequired[str]
