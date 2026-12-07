from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .endpoint import Endpoint, EndpointDict
from .enums.automatic_failover import AutomaticFailoverOrStr
from .enums.cluster_mode import ClusterModeOrStr
from .enums.data_tiering import DataTieringOrStr
from .enums.durability_replication_group import DurabilityReplicationGroupOrStr
from .enums.effective_durability import EffectiveDurabilityOrStr
from .enums.ip_discovery_variant_ttumqa import IpDiscoveryVariantTtumqaOrStr
from .enums.multi_az import MultiAzOrStr
from .enums.network_type_replication_group import NetworkTypeReplicationGroupOrStr
from .enums.storage_encryption_type import StorageEncryptionTypeOrStr
from .enums.transit_encryption_mode import TransitEncryptionModeOrStr
from .global_replication_group_info import GlobalReplicationGroupInfo, GlobalReplicationGroupInfoDict
from .log_delivery_configuration import LogDeliveryConfiguration, LogDeliveryConfigurationDict
from .node_group import NodeGroup, NodeGroupDict
from .replication_group_pending_modified_values import (
    ReplicationGroupPendingModifiedValues,
    ReplicationGroupPendingModifiedValuesDict,
)


class ReplicationGroupAmazonElastiCacheOperationsApi(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The identifier for the replication group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The user supplied description of the replication group."""

    global_replication_group_info: Optional[GlobalReplicationGroupInfo] = Field(
        default=UNSET, alias="GlobalReplicationGroupInfo"
    )
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current state of this replication group - creating, available, modifying, deleting, create-failed,
    snapshotting."""

    pending_modified_values: Optional[ReplicationGroupPendingModifiedValues] = Field(
        default=UNSET, alias="PendingModifiedValues"
    )
    member_clusters: Optional[list[str]] = Field(default=UNSET, alias="MemberClusters")
    """The names of all the cache clusters that are part of this replication group."""

    node_groups: Optional[list[NodeGroup]] = Field(default=UNSET, alias="NodeGroups")
    """A list of node groups in this replication group. For Valkey or Redis OSS (cluster mode disabled) replication
    groups, this is a single-element list. For Valkey or Redis OSS (cluster mode enabled) replication groups, the list
    contains an entry for each node group (shard)."""

    snapshotting_cluster_id: Optional[str] = Field(default=UNSET, alias="SnapshottingClusterId")
    """The cluster ID that is used as the daily snapshot source for the replication group."""

    automatic_failover: Optional[AutomaticFailoverOrStr] = Field(default=UNSET, alias="AutomaticFailover")
    """Indicates the status of automatic failover for this Valkey or Redis OSS replication group."""

    multi_az: Optional[MultiAzOrStr] = Field(default=UNSET, alias="MultiAZ")
    """A flag indicating if you have Multi-AZ enabled to enhance fault tolerance. For more information, see Minimizing
    Downtime: Multi-AZ"""

    configuration_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="ConfigurationEndpoint")
    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example,
    if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted.
    If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).
    Example: 05:00-09:00 If you do not specify this parameter, ElastiCache automatically chooses an appropriate time
    range. This parameter is only valid if the Engine parameter is redis."""

    cluster_enabled: Optional[bool] = Field(default=UNSET, alias="ClusterEnabled")
    """A flag indicating whether or not this replication group is cluster enabled; i.e., whether its data can be
    partitioned across multiple shards (API/CLI: node groups). Valid values: true | false"""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The name of the compute and memory capacity node type for each node in the replication group."""

    auth_token_enabled: Optional[bool] = Field(default=UNSET, alias="AuthTokenEnabled")
    """A flag that enables using an AuthToken (password) when issuing Valkey or Redis OSS commands. Default: false"""

    auth_token_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AuthTokenLastModifiedDate")
    """The date the auth token was last modified"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true. Required: Only available when creating a replication
    group in an Amazon VPC using Redis OSS version 3.2.6, 4.x or later. Default: false"""

    at_rest_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="AtRestEncryptionEnabled")
    """A flag that enables encryption at-rest on the cluster when set to true. In some cases, encryption at-rest may be
    enabled even when this value is false. Use StorageEncryptionType to view the effective encryption state of a
    cluster. You cannot modify the value of AtRestEncryptionEnabled after the cluster is created. Default: true when
    using Valkey, false when using Redis OSS"""

    member_clusters_outpost_arns: Optional[list[str]] = Field(default=UNSET, alias="MemberClustersOutpostArns")
    """The outpost ARNs of the replication group's member clusters."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the disk in the cluster."""

    storage_encryption_type: Optional[StorageEncryptionTypeOrStr] = Field(default=UNSET, alias="StorageEncryptionType")
    """Indicates the type of encryption for data stored at rest in the replication group. The value is none if at-rest
    encryption is not enabled, sse-elasticache if an ElastiCache service-managed key is used, or sse-kms if a
    customer-managed KMS key is used."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the replication group."""

    user_group_ids: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIds")
    """The ID of the user group associated to the replication group."""

    log_delivery_configurations: Optional[list[LogDeliveryConfiguration]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Returns the destination, format and type of the logs."""

    replication_group_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplicationGroupCreateTime")
    """The date and time when the cluster was created."""

    data_tiering: Optional[DataTieringOrStr] = Field(default=UNSET, alias="DataTiering")
    """Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This
    parameter must be set to true when using r6gd nodes. For more information, see Data tiering."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey 7.2 and above, or Redis OSS engine version 6.0 and above, set this parameter to yes if
    you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous
    versions."""

    network_type: Optional[NetworkTypeReplicationGroupOrStr] = Field(default=UNSET, alias="NetworkType")
    """Must be either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS
    engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances built on the Nitro system."""

    ip_discovery: Optional[IpDiscoveryVariantTtumqaOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type you choose when modifying a cluster, either ipv4 | ipv6. IPv6 is supported for workloads using
    Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all
    instances built on the Nitro system."""

    transit_encryption_mode: Optional[TransitEncryptionModeOrStr] = Field(default=UNSET, alias="TransitEncryptionMode")
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime."""

    cluster_mode: Optional[ClusterModeOrStr] = Field(default=UNSET, alias="ClusterMode")
    """Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to
    Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and
    cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then
    complete cluster mode configuration and set the cluster mode to Enabled."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine used in a replication group. The options are valkey, memcached or redis."""

    durability: Optional[DurabilityReplicationGroupOrStr] = Field(default=UNSET, alias="Durability")
    """The durability setting of the replication group. For more information, see Durability."""

    effective_durability: Optional[EffectiveDurabilityOrStr] = Field(default=UNSET, alias="EffectiveDurability")
    """The effective durability of the replication group. When Durability is set to default, the service resolves the
    actual durability based on the engine version, cluster mode, and other parameters. This field reflects the resolved
    value. For more information, see Configuring Durability."""


class ReplicationGroupAmazonElastiCacheOperationsApiDict(TypedDict):
    replication_group_id: NotRequired[str]
    description: NotRequired[str]
    global_replication_group_info: NotRequired[GlobalReplicationGroupInfoDict]
    status: NotRequired[str]
    pending_modified_values: NotRequired[ReplicationGroupPendingModifiedValuesDict]
    member_clusters: NotRequired[list[str]]
    node_groups: NotRequired[list[NodeGroupDict]]
    snapshotting_cluster_id: NotRequired[str]
    automatic_failover: NotRequired[AutomaticFailoverOrStr]
    multi_az: NotRequired[MultiAzOrStr]
    configuration_endpoint: NotRequired[EndpointDict]
    snapshot_retention_limit: NotRequired[int]
    snapshot_window: NotRequired[str]
    cluster_enabled: NotRequired[bool]
    cache_node_type: NotRequired[str]
    auth_token_enabled: NotRequired[bool]
    auth_token_last_modified_date: NotRequired[RFC3339DateTime]
    transit_encryption_enabled: NotRequired[bool]
    at_rest_encryption_enabled: NotRequired[bool]
    member_clusters_outpost_arns: NotRequired[list[str]]
    kms_key_id: NotRequired[str]
    storage_encryption_type: NotRequired[StorageEncryptionTypeOrStr]
    arn: NotRequired[str]
    user_group_ids: NotRequired[list[str]]
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationDict]]
    replication_group_create_time: NotRequired[RFC3339DateTime]
    data_tiering: NotRequired[DataTieringOrStr]
    auto_minor_version_upgrade: NotRequired[bool]
    network_type: NotRequired[NetworkTypeReplicationGroupOrStr]
    ip_discovery: NotRequired[IpDiscoveryVariantTtumqaOrStr]
    transit_encryption_mode: NotRequired[TransitEncryptionModeOrStr]
    cluster_mode: NotRequired[ClusterModeOrStr]
    engine: NotRequired[str]
    durability: NotRequired[DurabilityReplicationGroupOrStr]
    effective_durability: NotRequired[EffectiveDurabilityOrStr]
