from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_usage_limits import CacheUsageLimits, CacheUsageLimitsDict
from .enums.connection_type_amazon_elasti_cache_serverless_cache_api import (
    ConnectionTypeAmazonElastiCacheServerlessCacheApiOrStr,
)
from .enums.network_type_amazon_elasti_cache_serverless_cache_api import (
    NetworkTypeAmazonElastiCacheServerlessCacheApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class ActionCreateServerlessCacheRequest(SdkBaseModel):
    action: Literal["CreateServerlessCache"] = Field(default="CreateServerlessCache", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """User-provided identifier for the serverless cache. This parameter is stored as a lowercase string."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """User-provided description for the serverless cache. The default is NULL, i.e. if no description is provided then
    an empty string will be returned. The maximum length is 255 characters."""

    engine: str = Field(alias="Engine")
    """The name of the cache engine to be used for creating the serverless cache."""

    major_engine_version: Optional[str] = Field(default=UNSET, alias="MajorEngineVersion")
    """The version of the cache engine that will be used to create the serverless cache."""

    cache_usage_limits: Optional[CacheUsageLimits] = Field(default=UNSET, alias="CacheUsageLimits")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """ARN of the customer managed key for encrypting the data at rest. If no KMS key is provided, a default service key
    is used."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """A list of the one or more VPC security groups to be associated with the serverless cache. The security group will
    authorize traffic access for the VPC end-point (private-link). If no other information is given this will be the
    VPC’s Default Security Group that is associated with the cluster VPC end-point."""

    snapshot_arns_to_restore: Optional[list[str]] = Field(default=UNSET, alias="SnapshotArnsToRestore")
    """The ARN(s) of the snapshot that the new serverless cache will be created from. Available for Valkey, Redis OSS
    and Serverless Memcached only."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of tags (key, value) pairs to be added to the serverless cache resource. Default is NULL."""

    user_group_id: Optional[str] = Field(default=UNSET, alias="UserGroupId")
    """The identifier of the UserGroup to be associated with the serverless cache. Available for Valkey and Redis OSS
    only. Default is NULL."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """A list of the identifiers of the subnets where the VPC endpoint for the serverless cache will be deployed. All
    the subnetIds must belong to the same VPC."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic snapshots before deleting them. Available for Valkey,
    Redis OSS and Serverless Memcached only. The maximum value allowed is 35 days."""

    daily_snapshot_time: Optional[str] = Field(default=UNSET, alias="DailySnapshotTime")
    """The daily time that snapshots will be created from the new serverless cache. By default this number is populated
    with 0, i.e. no snapshots will be created on an automatic daily basis. Available for Valkey, Redis OSS and
    Serverless Memcached only."""

    network_type: Optional[NetworkTypeAmazonElastiCacheServerlessCacheApiOrStr] = Field(
        default=UNSET, alias="NetworkType"
    )
    """The IP protocol version used by the serverless cache. Must be either ipv4 | ipv6 | dual_stack. ipv6 is only
    supported with IPv6-only subnets. If not specified, defaults to ipv4, unless all provided subnets are IPv6-only, in
    which case it defaults to ipv6."""

    connection_type: Optional[ConnectionTypeAmazonElastiCacheServerlessCacheApiOrStr] = Field(
        default=UNSET, alias="ConnectionType"
    )
    """The connection type for the serverless cache. Must be either vpc | public. Use vpc to access the cache through a
    VPC endpoint, or public to access the cache over the internet. If not specified, defaults to vpc. This value cannot
    be changed after the serverless cache is created. Setting this to public requires Valkey 9 or above."""


class ActionCreateServerlessCacheRequestDict(TypedDict):
    action: Literal["CreateServerlessCache"]
    version: Literal["2015-02-02"]
    serverless_cache_name: str
    description: NotRequired[str]
    engine: str
    major_engine_version: NotRequired[str]
    cache_usage_limits: NotRequired[CacheUsageLimitsDict]
    kms_key_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    snapshot_arns_to_restore: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    user_group_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    snapshot_retention_limit: NotRequired[int]
    daily_snapshot_time: NotRequired[str]
    network_type: NotRequired[NetworkTypeAmazonElastiCacheServerlessCacheApiOrStr]
    connection_type: NotRequired[ConnectionTypeAmazonElastiCacheServerlessCacheApiOrStr]
