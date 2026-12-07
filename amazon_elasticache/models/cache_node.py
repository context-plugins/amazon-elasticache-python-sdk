from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class CacheNode(SdkBaseModel):
    cache_node_id: Optional[str] = Field(default=UNSET, alias="CacheNodeId")
    """The cache node identifier. A node ID is a numeric identifier (0001, 0002, etc.). The combination of cluster ID
    and node ID uniquely identifies every cache node used in a customer's Amazon account."""

    cache_node_status: Optional[str] = Field(default=UNSET, alias="CacheNodeStatus")
    """The current state of this cache node, one of the following values: available, creating, rebooting, or
    deleting."""

    cache_node_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CacheNodeCreateTime")
    """The date and time when the cache node was created."""

    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")
    parameter_group_status: Optional[str] = Field(default=UNSET, alias="ParameterGroupStatus")
    """The status of the parameter group applied to this cache node."""

    source_cache_node_id: Optional[str] = Field(default=UNSET, alias="SourceCacheNodeId")
    """The ID of the primary node to which this read replica node is synchronized. If this field is empty, this node is
    not associated with a primary cluster."""

    customer_availability_zone: Optional[str] = Field(default=UNSET, alias="CustomerAvailabilityZone")
    """The Availability Zone where this node was created and now resides."""

    customer_outpost_arn: Optional[str] = Field(default=UNSET, alias="CustomerOutpostArn")
    """The customer outpost ARN of the cache node."""


class CacheNodeDict(TypedDict):
    cache_node_id: NotRequired[str]
    cache_node_status: NotRequired[str]
    cache_node_create_time: NotRequired[RFC3339DateTime]
    endpoint: NotRequired[EndpointDict]
    parameter_group_status: NotRequired[str]
    source_cache_node_id: NotRequired[str]
    customer_availability_zone: NotRequired[str]
    customer_outpost_arn: NotRequired[str]
