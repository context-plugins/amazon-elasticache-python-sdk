from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cache_usage_limits import CacheUsageLimits, CacheUsageLimitsDict
from .endpoint import Endpoint, EndpointDict
from .enums.connection_type_serverless_cache import ConnectionTypeServerlessCacheOrStr
from .enums.network_type_serverless_cache import NetworkTypeServerlessCacheOrStr
from .enums.storage_encryption_type_serverless_cache import StorageEncryptionTypeServerlessCacheOrStr
from .migration_summary import MigrationSummary, MigrationSummaryDict


class ServerlessCacheAmazonElastiCacheServerlessCacheApi(SdkBaseModel):
    serverless_cache_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheName")
    """The unique identifier of the serverless cache."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the serverless cache."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """When the serverless cache was created."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the serverless cache. The allowed values are CREATING, AVAILABLE, DELETING, CREATE-FAILED
    and MODIFYING."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine the serverless cache is compatible with."""

    major_engine_version: Optional[str] = Field(default=UNSET, alias="MajorEngineVersion")
    """The version number of the engine the serverless cache is compatible with."""

    full_engine_version: Optional[str] = Field(default=UNSET, alias="FullEngineVersion")
    """The name and version number of the engine the serverless cache is compatible with."""

    cache_usage_limits: Optional[CacheUsageLimits] = Field(default=UNSET, alias="CacheUsageLimits")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the Amazon Web Services Key Management Service (KMS) key that is used to encrypt data at rest in the
    serverless cache."""

    storage_encryption_type: Optional[StorageEncryptionTypeServerlessCacheOrStr] = Field(
        default=UNSET, alias="StorageEncryptionType"
    )
    """Indicates the type of encryption for data stored at rest in the serverless cache. Serverless caches are always
    encrypted at rest. The value is sse-elasticache if an ElastiCache service-managed key is used, or sse-kms if a
    customer-managed KMS key is used."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the EC2 security groups associated with the serverless cache."""

    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")
    reader_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="ReaderEndpoint")
    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The Amazon Resource Name (ARN) of the serverless cache."""

    user_group_id: Optional[str] = Field(default=UNSET, alias="UserGroupId")
    """The identifier of the user group associated with the serverless cache. Available for Valkey and Redis OSS only.
    Default is NULL."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """If no subnet IDs are given and your VPC is in us-west-1, then ElastiCache will select 2 default subnets across
    AZs in your VPC. For all other Regions, if no subnet IDs are given then ElastiCache will select 3 default subnets
    across AZs in your default VPC."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic snapshots before deleting them. Available for Valkey,
    Redis OSS and Serverless Memcached only. The maximum value allowed is 35 days."""

    daily_snapshot_time: Optional[str] = Field(default=UNSET, alias="DailySnapshotTime")
    """The daily time that a cache snapshot will be created. Default is NULL, i.e. snapshots will not be created at a
    specific time on a daily basis. Available for Valkey, Redis OSS and Serverless Memcached only."""

    network_type: Optional[NetworkTypeServerlessCacheOrStr] = Field(default=UNSET, alias="NetworkType")
    """The type of IP address protocol used by the serverless cache. Must be either ipv4 | ipv6 | dual_stack. ipv6 is
    only supported with IPv6-only subnets. If not specified, defaults to ipv4, unless all provided subnets are
    IPv6-only, in which case it defaults to ipv6."""

    connection_type: Optional[ConnectionTypeServerlessCacheOrStr] = Field(default=UNSET, alias="ConnectionType")
    """The connection type for the serverless cache. Must be either vpc | public. If not specified, defaults to vpc."""

    migration: Optional[MigrationSummary] = Field(default=UNSET, alias="Migration")


class ServerlessCacheAmazonElastiCacheServerlessCacheApiDict(TypedDict):
    serverless_cache_name: NotRequired[str]
    description: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    engine: NotRequired[str]
    major_engine_version: NotRequired[str]
    full_engine_version: NotRequired[str]
    cache_usage_limits: NotRequired[CacheUsageLimitsDict]
    kms_key_id: NotRequired[str]
    storage_encryption_type: NotRequired[StorageEncryptionTypeServerlessCacheOrStr]
    security_group_ids: NotRequired[list[str]]
    endpoint: NotRequired[EndpointDict]
    reader_endpoint: NotRequired[EndpointDict]
    arn: NotRequired[str]
    user_group_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    snapshot_retention_limit: NotRequired[int]
    daily_snapshot_time: NotRequired[str]
    network_type: NotRequired[NetworkTypeServerlessCacheOrStr]
    connection_type: NotRequired[ConnectionTypeServerlessCacheOrStr]
    migration: NotRequired[MigrationSummaryDict]
