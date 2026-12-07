from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedCacheNodesOffering(SdkBaseModel):
    reserved_cache_nodes_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodesOfferingId")
    """A unique identifier for the reserved cache node offering."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type for the reserved cache node. The following node types are supported by ElastiCache. Generally
    speaking, the current generation types provide more memory and computational power at lower cost when compared to
    their equivalent previous generation counterparts. General purpose: Current generation: M7g node types:
    cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge, cache.m7g.12xlarge,
    cache.m7g.16xlarge For region availability, see Supported Node Types M6g node types (available only for Redis OSS
    engine version 5.0.6 onward and for Memcac"""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the offering. in seconds."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The fixed price charged for this offering."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The hourly price charged for this offering."""

    product_description: Optional[str] = Field(default=UNSET, alias="ProductDescription")
    """The cache engine used by the offering."""

    offering_type: Optional[str] = Field(default=UNSET, alias="OfferingType")
    """The offering type."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring price charged to run this reserved cache node."""


class ReservedCacheNodesOfferingDict(TypedDict):
    reserved_cache_nodes_offering_id: NotRequired[str]
    cache_node_type: NotRequired[str]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    product_description: NotRequired[str]
    offering_type: NotRequired[str]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
