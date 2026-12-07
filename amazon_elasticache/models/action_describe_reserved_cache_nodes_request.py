from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeReservedCacheNodesRequest(SdkBaseModel):
    action: Literal["DescribeReservedCacheNodes"] = Field(default="DescribeReservedCacheNodes", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    reserved_cache_node_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodeId")
    """The reserved cache node identifier filter value. Use this parameter to show only the reservation that matches the
    specified reservation ID."""

    reserved_cache_nodes_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedCacheNodesOfferingId")
    """The offering identifier filter value. Use this parameter to show only purchased reservations matching the
    specified offering identifier."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type filter value. Use this parameter to show only those reservations matching the specified cache
    node type. The following node types are supported by ElastiCache. Generally speaking, the current generation types
    provide more memory and computational power at lower cost when compared to their equivalent previous generation
    counterparts. General purpose: Current generation: M7g node types: cache.m7g.large, cache.m7g.xlarge,
    cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge, cache.m7g.12xlarge, cache.m7g.16xlarge For region
    availability, see Supported Node Types M6g node ty"""

    duration: Optional[str] = Field(default=UNSET, alias="Duration")
    """The duration filter value, specified in years or seconds. Use this parameter to show only reservations for this
    duration. Valid Values: 1 | 3 | 31536000 | 94608000"""

    product_description: Optional[str] = Field(default=UNSET, alias="ProductDescription")
    """The product description filter value. Use this parameter to show only those reservations matching the specified
    product description."""

    offering_type: Optional[str] = Field(default=UNSET, alias="OfferingType")
    """The offering type filter value. Use this parameter to show only the available offerings matching the specified
    offering type. Valid values: "Light Utilization"|"Medium Utilization"|"Heavy Utilization"|"All Upfront"|"Partial
    Upfront"| "No Upfront"
    """

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a marker is included in the response so that the remaining results can be retrieved. Default: 100
    Constraints: minimum 20; maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional marker returned from a prior request. Use this marker for pagination of results from this operation.
    If this parameter is specified, the response includes only records beyond the marker, up to the value specified by
    MaxRecords."""


class ActionDescribeReservedCacheNodesRequestDict(TypedDict):
    action: Literal["DescribeReservedCacheNodes"]
    version: Literal["2015-02-02"]
    reserved_cache_node_id: NotRequired[str]
    reserved_cache_nodes_offering_id: NotRequired[str]
    cache_node_type: NotRequired[str]
    duration: NotRequired[str]
    product_description: NotRequired[str]
    offering_type: NotRequired[str]
    max_records: NotRequired[int]
    marker: NotRequired[str]
