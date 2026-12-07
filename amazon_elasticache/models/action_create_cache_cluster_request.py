from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.az_mode import AzModeOrStr
from .enums.ip_discovery_variant_wodyik import IpDiscoveryVariantWodyikOrStr
from .enums.network_type_variant_jzfevc import NetworkTypeVariantJzfevcOrStr
from .enums.outpost_mode import OutpostModeOrStr
from .log_delivery_configuration_request import LogDeliveryConfigurationRequest, LogDeliveryConfigurationRequestDict
from .tag_model import TagModel, TagModelDict


class ActionCreateCacheClusterRequest(SdkBaseModel):
    action: Literal["CreateCacheCluster"] = Field(default="CreateCacheCluster", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: str = Field(alias="CacheClusterId")
    """The node group (shard) identifier. This parameter is stored as a lowercase string. Constraints: A name must
    contain from 1 to 50 alphanumeric characters or hyphens. The first character must be a letter. A name cannot end
    with a hyphen or contain two consecutive hyphens."""

    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The ID of the replication group to which this cluster should belong. If this parameter is specified, the cluster
    is added to the specified replication group as a read replica; otherwise, the cluster is a standalone primary that
    is not part of any replication group. If the specified replication group is Multi-AZ enabled and the Availability
    Zone is not specified, the cluster is created in Availability Zones that provide the best spread of read replicas
    across Availability Zones. This parameter is only valid if the Engine parameter is redis."""

    az_mode: Optional[AzModeOrStr] = Field(default=UNSET, alias="AZMode")
    """Specifies whether the nodes in this Memcached cluster are created in a single Availability Zone or created across
    multiple Availability Zones in the cluster's region. This parameter is only supported for Memcached clusters. If the
    AZMode and PreferredAvailabilityZones are not specified, ElastiCache assumes single-az mode."""

    preferred_availability_zone: Optional[str] = Field(default=UNSET, alias="PreferredAvailabilityZone")
    """The EC2 Availability Zone in which the cluster is created. All nodes belonging to this cluster are placed in the
    preferred Availability Zone. If you want to create your nodes across multiple Availability Zones, use
    PreferredAvailabilityZones. Default: System chosen Availability Zone."""

    preferred_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="PreferredAvailabilityZones")
    """A list of the Availability Zones in which cache nodes are created. The order of the zones in the list is not
    important. This option is only supported on Memcached. If you are creating your cluster in an Amazon VPC
    (recommended) you can only locate nodes in Availability Zones that are associated with the subnets in the selected
    subnet group. The number of Availability Zones listed must equal the value of NumCacheNodes. If you want all the
    nodes in the same Availability Zone, use PreferredAvailabilityZone instead, or repeat the Availability Zone multiple
    times in the list. Default: System chosen"""

    num_cache_nodes: Optional[int] = Field(default=UNSET, alias="NumCacheNodes")
    """The initial number of cache nodes that the cluster has. For clusters running Valkey or Redis OSS, this value must
    be 1. For clusters running Memcached, this value must be between 1 and 40. If you need more than 40 nodes for your
    Memcached cluster, please fill out the ElastiCache Limit Increase Request form at
    http://aws.amazon.com/contact-us/elasticache-node-limit-request/."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The compute and memory capacity of the nodes in the node group (shard). The following node types are supported by
    ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower
    cost when compared to their equivalent previous generation counterparts. General purpose: Current generation: M7g
    node types: cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge,
    cache.m7g.12xlarge, cache.m7g.16xlarge For region availability, see Supported Node Types M6g node types (available
    only for Redis OSS engine version 5.0."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the cache engine to be used for this cluster. Valid values for this parameter are: memcached |
    redis"""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version number of the cache engine to be used for this cluster. To view the supported cache engine versions,
    use the DescribeCacheEngineVersions operation. Important: You can upgrade to a newer engine version (see Selecting a
    Cache Engine and Version), but you cannot downgrade to an earlier engine version. If you want to use an earlier
    engine version, you must delete the existing cluster or replication group and create it anew with the earlier engine
    version."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the parameter group to associate with this cluster. If this argument is omitted, the default
    parameter group for the specified engine is used. You cannot use any parameter group which has cluster-enabled='yes'
    when creating a cluster."""

    cache_subnet_group_name: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupName")
    """The name of the subnet group to be used for the cluster. Use this parameter only when you are creating a cluster
    in an Amazon Virtual Private Cloud (Amazon VPC). If you're going to launch your cluster in an Amazon VPC, you need
    to create a subnet group before you start creating a cluster. For more information, see Subnets and Subnet
    Groups."""

    cache_security_group_names: Optional[list[str]] = Field(default=UNSET, alias="CacheSecurityGroupNames")
    """A list of security group names to associate with this cluster. Use this parameter only when you are creating a
    cluster outside of an Amazon Virtual Private Cloud (Amazon VPC)."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """One or more VPC security groups associated with the cluster. Use this parameter only when you are creating a
    cluster in an Amazon Virtual Private Cloud (Amazon VPC)."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource."""

    snapshot_arns: Optional[list[str]] = Field(default=UNSET, alias="SnapshotArns")
    """A single-element string list containing an Amazon Resource Name (ARN) that uniquely identifies a Valkey or Redis
    OSS RDB snapshot file stored in Amazon S3. The snapshot file is used to populate the node group (shard). The Amazon
    S3 object name in the ARN cannot contain any commas. This parameter is only valid if the Engine parameter is redis.
    Example of an Amazon S3 ARN: arn:aws:s3:::my_bucket/snapshot1.rdb"""

    snapshot_name: Optional[str] = Field(default=UNSET, alias="SnapshotName")
    """The name of a Valkey or Redis OSS snapshot from which to restore data into the new node group (shard). The
    snapshot status changes to restoring while the new node group (shard) is being created. This parameter is only valid
    if the Engine parameter is redis."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number on which each of the cache nodes accepts connections."""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon Simple Notification Service (SNS) topic to which notifications are
    sent. The Amazon SNS topic owner must be the same as the cluster owner."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes to
    opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic snapshots before deleting them. For example, if you
    set SnapshotRetentionLimit to 5, a snapshot taken today is retained for 5 days before being deleted. This parameter
    is only valid if the Engine parameter is redis. Default: 0 (i.e., automatic backups are disabled for this cache
    cluster)."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your node group (shard).
    Example: 05:00-09:00 If you do not specify this parameter, ElastiCache automatically chooses an appropriate time
    range. This parameter is only valid if the Engine parameter is redis."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """Reserved parameter. The password used to access a password protected server. Password constraints: Must be only
    printable ASCII characters. Must be at least 16 characters and no more than 128 characters in length. The only
    permitted printable special characters are !, &, #, $, ^, , and -. Other printable special characters cannot be used
    in the AUTH token. For more information, see AUTH password at http://redis.io/commands/AUTH."""

    outpost_mode: Optional[OutpostModeOrStr] = Field(default=UNSET, alias="OutpostMode")
    """Specifies whether the nodes in the cluster are created in a single outpost or across multiple outposts."""

    preferred_outpost_arn: Optional[str] = Field(default=UNSET, alias="PreferredOutpostArn")
    """The outpost ARN in which the cache cluster is created."""

    preferred_outpost_arns: Optional[list[str]] = Field(default=UNSET, alias="PreferredOutpostArns")
    """The outpost ARNs in which the cache cluster is created."""

    log_delivery_configurations: Optional[list[LogDeliveryConfigurationRequest]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Specifies the destination, format and type of the logs."""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true."""

    network_type: Optional[NetworkTypeVariantJzfevcOrStr] = Field(default=UNSET, alias="NetworkType")
    """Must be either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS
    engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all instances built on the Nitro
    system."""

    ip_discovery: Optional[IpDiscoveryVariantWodyikOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type you choose when modifying a cluster, either ipv4 | ipv6. IPv6 is supported for workloads using
    Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all
    instances built on the Nitro system."""


class ActionCreateCacheClusterRequestDict(TypedDict):
    action: Literal["CreateCacheCluster"]
    version: Literal["2015-02-02"]
    cache_cluster_id: str
    replication_group_id: NotRequired[str]
    az_mode: NotRequired[AzModeOrStr]
    preferred_availability_zone: NotRequired[str]
    preferred_availability_zones: NotRequired[list[str]]
    num_cache_nodes: NotRequired[int]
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
    outpost_mode: NotRequired[OutpostModeOrStr]
    preferred_outpost_arn: NotRequired[str]
    preferred_outpost_arns: NotRequired[list[str]]
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationRequestDict]]
    transit_encryption_enabled: NotRequired[bool]
    network_type: NotRequired[NetworkTypeVariantJzfevcOrStr]
    ip_discovery: NotRequired[IpDiscoveryVariantWodyikOrStr]
