from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cluster_mode import ClusterModeOrStr
from .enums.durability import DurabilityOrStr
from .enums.ip_discovery_variant_ybmtmj import IpDiscoveryVariantYbmtmjOrStr
from .enums.network_type_variant_jzfevc import NetworkTypeVariantJzfevcOrStr
from .enums.transit_encryption_mode_variant_oqoorr import TransitEncryptionModeVariantOqoorrOrStr
from .log_delivery_configuration_request import LogDeliveryConfigurationRequest, LogDeliveryConfigurationRequestDict
from .node_group_configuration import NodeGroupConfiguration, NodeGroupConfigurationDict
from .tag_model import TagModel, TagModelDict


class ActionCreateReplicationGroupRequest(SdkBaseModel):
    action: Literal["CreateReplicationGroup"] = Field(default="CreateReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The replication group identifier. This parameter is stored as a lowercase string. Constraints: A name must
    contain from 1 to 40 alphanumeric characters or hyphens. The first character must be a letter. A name cannot end
    with a hyphen or contain two consecutive hyphens."""

    replication_group_description: str = Field(alias="ReplicationGroupDescription")
    """A user-created description for the replication group."""

    global_replication_group_id: Optional[str] = Field(default=UNSET, alias="GlobalReplicationGroupId")
    """The name of the Global datastore"""

    primary_cluster_id: Optional[str] = Field(default=UNSET, alias="PrimaryClusterId")
    """The identifier of the cluster that serves as the primary for this replication group. This cluster must already
    exist and have a status of available. This parameter is not required if NumCacheClusters, NumNodeGroups, or
    ReplicasPerNodeGroup is specified."""

    automatic_failover_enabled: Optional[bool] = Field(default=UNSET, alias="AutomaticFailoverEnabled")
    """Specifies whether a read-only replica is automatically promoted to read/write primary if the existing primary
    fails. AutomaticFailoverEnabled must be enabled for Valkey or Redis OSS (cluster mode enabled) replication groups.
    Default: false"""

    multi_az_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAZEnabled")
    """A flag indicating if you have Multi-AZ enabled to enhance fault tolerance. For more information, see Minimizing
    Downtime: Multi-AZ."""

    num_cache_clusters: Optional[int] = Field(default=UNSET, alias="NumCacheClusters")
    """The number of clusters this replication group initially has. This parameter is not used if there is more than one
    node group (shard). You should use ReplicasPerNodeGroup instead. If AutomaticFailoverEnabled is true, the value of
    this parameter must be at least 2. If AutomaticFailoverEnabled is false you can omit this parameter (it will default
    to 1), or you can explicitly set it to a value between 2 and 6. The maximum permitted value for NumCacheClusters is
    6 (1 primary plus 5 replicas)."""

    preferred_cache_cluster_azs: Optional[list[str]] = Field(default=UNSET, alias="PreferredCacheClusterAZs")
    """A list of EC2 Availability Zones in which the replication group's clusters are created. The order of the
    Availability Zones in the list is the order in which clusters are allocated. The primary cluster is created in the
    first AZ in the list. This parameter is not used if there is more than one node group (shard). You should use
    NodeGroupConfiguration instead. If you are creating your replication group in an Amazon VPC (recommended), you can
    only locate clusters in Availability Zones associated with the subnets in the selected subnet group. The number of
    Availability Zones listed must equal the"""

    num_node_groups: Optional[int] = Field(default=UNSET, alias="NumNodeGroups")
    """An optional parameter that specifies the number of node groups (shards) for this Valkey or Redis OSS (cluster
    mode enabled) replication group. For Valkey or Redis OSS (cluster mode disabled) either omit this parameter or set
    it to 1. Default: 1"""

    replicas_per_node_group: Optional[int] = Field(default=UNSET, alias="ReplicasPerNodeGroup")
    """An optional parameter that specifies the number of replica nodes in each node group (shard). Valid values are 0
    to 5."""

    node_group_configuration: Optional[list[NodeGroupConfiguration]] = Field(
        default=UNSET, alias="NodeGroupConfiguration"
    )
    """A list of node group (shard) configuration options. Each node group (shard) configuration has the following
    members: PrimaryAvailabilityZone, ReplicaAvailabilityZones, ReplicaCount, and Slots. If you're creating a Valkey or
    Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled) replication group, you can use
    this parameter to individually configure each node group (shard), or you can omit this parameter. However, it is
    required when seeding a Valkey or Redis OSS (cluster mode enabled) cluster from a S3 rdb file. You must configure
    each node group (shard) using this p"""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The compute and memory capacity of the nodes in the node group (shard). The following node types are supported by
    ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower
    cost when compared to their equivalent previous generation counterparts. General purpose: Current generation: M7g
    node types: cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge,
    cache.m7g.12xlarge, cache.m7g.16xlarge For region availability, see Supported Node Types M6g node types (available
    only for Redis OSS engine version 5.0."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the cache engine to be used for the clusters in this replication group. The value must be set to
    valkey or redis."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the cache engine to be used for the clusters in this replication group. To view the
    supported cache engine versions, use the DescribeCacheEngineVersions operation. Important: You can upgrade to a
    newer engine version (see Selecting a Cache Engine and Version) in the ElastiCache User Guide, but you cannot
    downgrade to an earlier engine version. If you want to use an earlier engine version, you must delete the existing
    cluster or replication group and create it anew with the earlier engine version."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the parameter group to associate with this replication group. If this argument is omitted, the
    default cache parameter group for the specified engine is used. If you are running Valkey or Redis OSS version 3.2.4
    or later, only one node group (shard), and want to use a default parameter group, we recommend that you specify the
    parameter group by name. To create a Valkey or Redis OSS (cluster mode disabled) replication group, use
    CacheParameterGroupName=default.redis3.2. To create a Valkey or Redis OSS (cluster mode enabled) replication group,
    use CacheParameterGroupName=default.redi"""

    cache_subnet_group_name: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupName")
    """The name of the cache subnet group to be used for the replication group. If you're going to launch your cluster
    in an Amazon VPC, you need to create a subnet group before you start creating a cluster. For more information, see
    Subnets and Subnet Groups."""

    cache_security_group_names: Optional[list[str]] = Field(default=UNSET, alias="CacheSecurityGroupNames")
    """A list of cache security group names to associate with this replication group."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """One or more Amazon VPC security groups associated with this replication group. Use this parameter only when you
    are creating a replication group in an Amazon Virtual Private Cloud (Amazon VPC)."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. Tags are comma-separated key,value pairs (e.g. Key=myKey,
    Value=myKeyValue. You can include multiple tags as shown following: Key=myKey, Value=myKeyValue Key=mySecondKey,
    Value=mySecondKeyValue. Tags on replication groups will be replicated to all nodes."""

    snapshot_arns: Optional[list[str]] = Field(default=UNSET, alias="SnapshotArns")
    """A list of Amazon Resource Names (ARN) that uniquely identify the Valkey or Redis OSS RDB snapshot files stored in
    Amazon S3. The snapshot files are used to populate the new replication group. The Amazon S3 object name in the ARN
    cannot contain any commas. The new replication group will have the number of node groups (console: shards) specified
    by the parameter NumNodeGroups or the number of node groups configured by NodeGroupConfiguration regardless of the
    number of ARNs specified here. Example of an Amazon S3 ARN: arn:aws:s3:::my_bucket/snapshot1.rdb"""

    snapshot_name: Optional[str] = Field(default=UNSET, alias="SnapshotName")
    """The name of a snapshot from which to restore data into the new replication group. The snapshot status changes to
    restoring while the new replication group is being created."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid
    values for ddd are: sun mon tue wed thu fri sat Example: sun:23:00-mon:01:30"""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which each member of the replication group accepts connections."""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon Simple Notification Service (SNS) topic to which notifications are
    sent. The Amazon SNS topic owner must be the same as the cluster owner."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes to
    opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic snapshots before deleting them. For example, if you
    set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted.
    Default: 0 (i.e., automatic backups are disabled for this cluster)."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).
    Example: 05:00-09:00 If you do not specify this parameter, ElastiCache automatically chooses an appropriate time
    range."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """Reserved parameter. The password used to access a password protected server. AuthToken can be specified only on
    replication groups where TransitEncryptionEnabled is true. For HIPAA compliance, you must specify
    TransitEncryptionEnabled as true, an AuthToken, and a CacheSubnetGroup. Password constraints: Must be only printable
    ASCII characters. Must be at least 16 characters and no more than 128 characters in length. The only permitted
    printable special characters are !, &, #, $, ^, , and -. Other printable special characters cannot be used in the
    AUTH token. For more information, see AUTH passw"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true. This parameter is valid only if the Engine parameter
    is redis, the EngineVersion parameter is 3.2.6, 4.x or later, and the cluster is being created in an Amazon VPC. If
    you enable in-transit encryption, you must also specify a value for CacheSubnetGroup. Required: Only available when
    creating a replication group in an Amazon VPC using Redis OSS version 3.2.6, 4.x or later. Default: false For HIPAA
    compliance, you must specify TransitEncryptionEnabled as true, an AuthToken, and a CacheSubnetGroup."""

    at_rest_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="AtRestEncryptionEnabled")
    """A flag that enables encryption at-rest on the replication group when set to true. In some cases, encryption
    at-rest may be enabled even when this value is false. Use StorageEncryptionType to view the effective encryption
    state of a cluster. You cannot modify the value of AtRestEncryptionEnabled after the replication group is created.
    Default: true when using Valkey, false when using Redis OSS"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the disk in the cluster."""

    user_group_ids: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIds")
    """The user group to associate with the replication group."""

    log_delivery_configurations: Optional[list[LogDeliveryConfigurationRequest]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Specifies the destination, format and type of the logs."""

    data_tiering_enabled: Optional[bool] = Field(default=UNSET, alias="DataTieringEnabled")
    """Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This
    parameter must be set to true when using r6gd nodes. For more information, see Data tiering."""

    network_type: Optional[NetworkTypeVariantJzfevcOrStr] = Field(default=UNSET, alias="NetworkType")
    """Must be either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS
    engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the Nitro
    system."""

    ip_discovery: Optional[IpDiscoveryVariantYbmtmjOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type you choose when creating a replication group, either ipv4 | ipv6. IPv6 is supported for
    workloads using Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and
    above on all instances built on the Nitro system."""

    transit_encryption_mode: Optional[TransitEncryptionModeVariantOqoorrOrStr] = Field(
        default=UNSET, alias="TransitEncryptionMode"
    )
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. When setting
    TransitEncryptionEnabled to true, you can set your TransitEncryptionMode to preferred in the same request, to allow
    both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or Redis OSS clients
    to use encrypted connections you can modify the value to required to allow encrypted connections only. Setting
    TransitEncryptionMode to required is a two-step process that requires you to first set the TransitEncryptionMode to
    preferred, after that you can s"""

    cluster_mode: Optional[ClusterModeOrStr] = Field(default=UNSET, alias="ClusterMode")
    """Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to
    Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and
    cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then
    complete cluster mode configuration and set the cluster mode to Enabled."""

    serverless_cache_snapshot_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheSnapshotName")
    """The name of the snapshot used to create a replication group. Available for Valkey, Redis OSS only."""

    durability: Optional[DurabilityOrStr] = Field(default=UNSET, alias="Durability")
    """Specifies the durability setting for the replication group. When set to default, the service determines the
    effective durability based on the engine version, cluster mode, and other parameters. The resolved setting is
    reflected in the EffectiveDurability property of the replication group. For more information, see Durability."""


class ActionCreateReplicationGroupRequestDict(TypedDict):
    action: Literal["CreateReplicationGroup"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    replication_group_description: str
    global_replication_group_id: NotRequired[str]
    primary_cluster_id: NotRequired[str]
    automatic_failover_enabled: NotRequired[bool]
    multi_az_enabled: NotRequired[bool]
    num_cache_clusters: NotRequired[int]
    preferred_cache_cluster_azs: NotRequired[list[str]]
    num_node_groups: NotRequired[int]
    replicas_per_node_group: NotRequired[int]
    node_group_configuration: NotRequired[list[NodeGroupConfigurationDict]]
    cache_node_type: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    cache_parameter_group_name: NotRequired[str]
    cache_subnet_group_name: NotRequired[str]
    cache_security_group_names: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
    snapshot_arns: NotRequired[list[str]]
    snapshot_name: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    port: NotRequired[int]
    notification_topic_arn: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    snapshot_retention_limit: NotRequired[int]
    snapshot_window: NotRequired[str]
    auth_token: NotRequired[str]
    transit_encryption_enabled: NotRequired[bool]
    at_rest_encryption_enabled: NotRequired[bool]
    kms_key_id: NotRequired[str]
    user_group_ids: NotRequired[list[str]]
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationRequestDict]]
    data_tiering_enabled: NotRequired[bool]
    network_type: NotRequired[NetworkTypeVariantJzfevcOrStr]
    ip_discovery: NotRequired[IpDiscoveryVariantYbmtmjOrStr]
    transit_encryption_mode: NotRequired[TransitEncryptionModeVariantOqoorrOrStr]
    cluster_mode: NotRequired[ClusterModeOrStr]
    serverless_cache_snapshot_name: NotRequired[str]
    durability: NotRequired[DurabilityOrStr]
