from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cache_node import CacheNode, CacheNodeDict
from .cache_parameter_group_status import CacheParameterGroupStatus, CacheParameterGroupStatusDict
from .cache_security_group_membership import CacheSecurityGroupMembership, CacheSecurityGroupMembershipDict
from .endpoint import Endpoint, EndpointDict
from .enums.ip_discovery import IpDiscoveryOrStr
from .enums.network_type import NetworkTypeOrStr
from .enums.transit_encryption_mode import TransitEncryptionModeOrStr
from .log_delivery_configuration import LogDeliveryConfiguration, LogDeliveryConfigurationDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict
from .pending_modified_values import PendingModifiedValues, PendingModifiedValuesDict
from .security_group_membership import SecurityGroupMembership, SecurityGroupMembershipDict


class CacheCluster(SdkBaseModel):
    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The user-supplied identifier of the cluster. This identifier is a unique key that identifies a cluster."""

    configuration_endpoint: Optional[Endpoint] = Field(default=UNSET, alias="ConfigurationEndpoint")
    client_download_landing_page: Optional[str] = Field(default=UNSET, alias="ClientDownloadLandingPage")
    """The URL of the web page where you can download the latest ElastiCache client library."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The name of the compute and memory capacity node type for the cluster. The following node types are supported by
    ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower
    cost when compared to their equivalent previous generation counterparts. General purpose: Current generation: M7g
    node types: cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge, cache.m7g.8xlarge,
    cache.m7g.12xlarge, cache.m7g.16xlarge For region availability, see Supported Node Types M6g node types (available
    only for Redis OSS engine version 5.0.6"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the cache engine (memcached or redis) to be used for this cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the cache engine that is used in this cluster."""

    cache_cluster_status: Optional[str] = Field(default=UNSET, alias="CacheClusterStatus")
    """The current state of this cluster, one of the following values: available, creating, deleted, deleting,
    incompatible-network, modifying, rebooting cluster nodes, restore-failed, or snapshotting."""

    num_cache_nodes: Optional[int] = Field(default=UNSET, alias="NumCacheNodes")
    """The number of cache nodes in the cluster. For clusters running Valkey or Redis OSS, this value must be 1. For
    clusters running Memcached, this value must be between 1 and 40."""

    preferred_availability_zone: Optional[str] = Field(default=UNSET, alias="PreferredAvailabilityZone")
    """The name of the Availability Zone in which the cluster is located or "Multiple" if the cache nodes are located in
    different Availability Zones."""

    preferred_outpost_arn: Optional[str] = Field(default=UNSET, alias="PreferredOutpostArn")
    """The outpost ARN in which the cache cluster is created."""

    cache_cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CacheClusterCreateTime")
    """The date and time when the cluster was created."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid
    values for ddd are: sun mon tue wed thu fri sat Example: sun:23:00-mon:01:30"""

    pending_modified_values: Optional[PendingModifiedValues] = Field(default=UNSET, alias="PendingModifiedValues")
    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="NotificationConfiguration"
    )
    cache_security_groups: Optional[list[CacheSecurityGroupMembership]] = Field(
        default=UNSET, alias="CacheSecurityGroups"
    )
    """A list of cache security group elements, composed of name and status sub-elements."""

    cache_parameter_group: Optional[CacheParameterGroupStatus] = Field(default=UNSET, alias="CacheParameterGroup")
    cache_subnet_group_name: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupName")
    """The name of the cache subnet group associated with the cluster."""

    cache_nodes: Optional[list[CacheNode]] = Field(default=UNSET, alias="CacheNodes")
    """A list of cache nodes that are members of the cluster."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey or Redis OSS engine version 6.0 or later, set this parameter to yes if you want to
    opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions."""

    security_groups: Optional[list[SecurityGroupMembership]] = Field(default=UNSET, alias="SecurityGroups")
    """A list of VPC Security Groups associated with the cluster."""

    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The replication group to which this cluster belongs. If this field is empty, the cluster is not associated with
    any replication group."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example,
    if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted.
    If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your cluster. Example:
    05:00-09:00"""

    auth_token_enabled: Optional[bool] = Field(default=UNSET, alias="AuthTokenEnabled")
    """A flag that enables using an AuthToken (password) when issuing Valkey or Redis OSS commands. Default: false"""

    auth_token_last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AuthTokenLastModifiedDate")
    """The date the auth token was last modified"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true. Required: Only available when creating a replication
    group in an Amazon VPC using Redis OSS version 3.2.6, 4.x or later. Default: false"""

    at_rest_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="AtRestEncryptionEnabled")
    """A flag that enables encryption at-rest when set to true. You cannot modify the value of AtRestEncryptionEnabled
    after the cluster is created. To enable at-rest encryption on a cluster you must set AtRestEncryptionEnabled to true
    when you create a cluster. Required: Only available when creating a replication group in an Amazon VPC using Redis
    OSS version 3.2.6, 4.x or later. Default: false"""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the cache cluster."""

    replication_group_log_delivery_enabled: Optional[bool] = Field(
        default=UNSET, alias="ReplicationGroupLogDeliveryEnabled"
    )
    """A boolean value indicating whether log delivery is enabled for the replication group."""

    log_delivery_configurations: Optional[list[LogDeliveryConfiguration]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Returns the destination, format and type of the logs."""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="NetworkType")
    """Must be either ipv4 | ipv6 | dual_stack. IPv6 is supported for workloads using Valkey 7.2 and above, Redis OSS
    engine version 6.2 7.1 or Memcached engine version 1.6.6 and above on all instances built on the Nitro system."""

    ip_discovery: Optional[IpDiscoveryOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type associated with the cluster, either ipv4 | ipv6. IPv6 is supported for workloads using Valkey
    7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all instances
    built on the Nitro system."""

    transit_encryption_mode: Optional[TransitEncryptionModeOrStr] = Field(default=UNSET, alias="TransitEncryptionMode")
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime."""


class CacheClusterDict(TypedDict):
    cache_cluster_id: NotRequired[str]
    configuration_endpoint: NotRequired[EndpointDict]
    client_download_landing_page: NotRequired[str]
    cache_node_type: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    cache_cluster_status: NotRequired[str]
    num_cache_nodes: NotRequired[int]
    preferred_availability_zone: NotRequired[str]
    preferred_outpost_arn: NotRequired[str]
    cache_cluster_create_time: NotRequired[RFC3339DateTime]
    preferred_maintenance_window: NotRequired[str]
    pending_modified_values: NotRequired[PendingModifiedValuesDict]
    notification_configuration: NotRequired[NotificationConfigurationDict]
    cache_security_groups: NotRequired[list[CacheSecurityGroupMembershipDict]]
    cache_parameter_group: NotRequired[CacheParameterGroupStatusDict]
    cache_subnet_group_name: NotRequired[str]
    cache_nodes: NotRequired[list[CacheNodeDict]]
    auto_minor_version_upgrade: NotRequired[bool]
    security_groups: NotRequired[list[SecurityGroupMembershipDict]]
    replication_group_id: NotRequired[str]
    snapshot_retention_limit: NotRequired[int]
    snapshot_window: NotRequired[str]
    auth_token_enabled: NotRequired[bool]
    auth_token_last_modified_date: NotRequired[RFC3339DateTime]
    transit_encryption_enabled: NotRequired[bool]
    at_rest_encryption_enabled: NotRequired[bool]
    arn: NotRequired[str]
    replication_group_log_delivery_enabled: NotRequired[bool]
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationDict]]
    network_type: NotRequired[NetworkTypeOrStr]
    ip_discovery: NotRequired[IpDiscoveryOrStr]
    transit_encryption_mode: NotRequired[TransitEncryptionModeOrStr]
