from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_token_update_strategy import AuthTokenUpdateStrategyOrStr
from .enums.cluster_mode import ClusterModeOrStr
from .enums.durability_variant_xgnqjm import DurabilityVariantXgnqjmOrStr
from .enums.ip_discovery_variant_wodyik import IpDiscoveryVariantWodyikOrStr
from .enums.transit_encryption_mode_variant_qdyhgk import TransitEncryptionModeVariantQdyhgkOrStr
from .log_delivery_configuration_request import LogDeliveryConfigurationRequest, LogDeliveryConfigurationRequestDict


class ActionModifyReplicationGroupRequest(SdkBaseModel):
    action: Literal["ModifyReplicationGroup"] = Field(default="ModifyReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The identifier of the replication group to modify."""

    replication_group_description: Optional[str] = Field(default=UNSET, alias="ReplicationGroupDescription")
    """A description for the replication group. Maximum length is 255 characters."""

    primary_cluster_id: Optional[str] = Field(default=UNSET, alias="PrimaryClusterId")
    """For replication groups with a single primary, if this parameter is specified, ElastiCache promotes the specified
    cluster in the specified replication group to the primary role. The nodes of all other clusters in the replication
    group are read replicas."""

    snapshotting_cluster_id: Optional[str] = Field(default=UNSET, alias="SnapshottingClusterId")
    """The cluster ID that is used as the daily snapshot source for the replication group. This parameter cannot be set
    for Valkey or Redis OSS (cluster mode enabled) replication groups."""

    automatic_failover_enabled: Optional[bool] = Field(default=UNSET, alias="AutomaticFailoverEnabled")
    """Determines whether a read replica is automatically promoted to read/write primary if the existing primary
    encounters a failure. Valid values: true | false"""

    multi_az_enabled: Optional[bool] = Field(default=UNSET, alias="MultiAZEnabled")
    """A flag to indicate MultiAZ is enabled."""

    node_group_id: Optional[str] = Field(default=UNSET, alias="NodeGroupId")
    """Deprecated. This parameter is not used."""

    cache_security_group_names: Optional[list[str]] = Field(default=UNSET, alias="CacheSecurityGroupNames")
    """A list of cache security group names to authorize for the clusters in this replication group. This change is
    asynchronously applied as soon as possible. This parameter can be used only with replication group containing
    clusters running outside of an Amazon Virtual Private Cloud (Amazon VPC). Constraints: Must contain no more than 255
    alphanumeric characters. Must not be Default."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """Specifies the VPC Security Groups associated with the clusters in the replication group. This parameter can be
    used only with replication group containing clusters running in an Amazon Virtual Private Cloud (Amazon VPC)."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid
    values for ddd are: sun mon tue wed thu fri sat Example: sun:23:00-mon:01:30"""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications are sent. The Amazon SNS topic
    owner must be same as the replication group owner."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group to apply to all of the clusters in this replication group. This change is
    asynchronously applied as soon as possible for parameters when the ApplyImmediately parameter is specified as true
    for this request."""

    notification_topic_status: Optional[str] = Field(default=UNSET, alias="NotificationTopicStatus")
    """The status of the Amazon SNS notification topic for the replication group. Notifications are sent only if the
    status is active. Valid values: active | inactive"""

    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    """If true, this parameter causes the modifications in this request and any pending modifications to be applied,
    asynchronously and as soon as possible, regardless of the PreferredMaintenanceWindow setting for the replication
    group. If false, changes to the nodes in the replication group are applied on the next maintenance reboot, or the
    next failure reboot, whichever occurs first. Valid values: true | false Default: false"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Modifies the engine listed in a replication group message. The options are valkey, memcached or redis."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The upgraded version of the cache engine to be run on the clusters in the replication group. Important: You can
    upgrade to a newer engine version (see Selecting a Cache Engine and Version), but you cannot downgrade to an earlier
    engine version. If you want to use an earlier engine version, you must delete the existing replication group and
    create it anew with the earlier engine version."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey or Redis OSS engine version 6.0 or later, set this parameter to yes if you want to
    opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous versions."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic node group (shard) snapshots before deleting them. For
    example, if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being
    deleted. Important If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of the node group (shard)
    specified by SnapshottingClusterId. Example: 05:00-09:00 If you do not specify this parameter, ElastiCache
    automatically chooses an appropriate time range."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """A valid cache node type that you want to scale this replication group to."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """Reserved parameter. The password used to access a password protected server. This parameter must be specified
    with the auth-token-update-strategy parameter. Password constraints: Must be only printable ASCII characters Must be
    at least 16 characters and no more than 128 characters in length Cannot contain any of the following characters:
    '/', '"', or '@', '%' For more information, see AUTH password at AUTH."""

    auth_token_update_strategy: Optional[AuthTokenUpdateStrategyOrStr] = Field(
        default=UNSET, alias="AuthTokenUpdateStrategy"
    )
    """Specifies the strategy to use to update the AUTH token. This parameter must be specified with the auth-token
    parameter. Possible values: ROTATE - default, if no update strategy is provided SET - allowed only after ROTATE
    DELETE - allowed only when transitioning to RBAC For more information, see Authenticating Users with AUTH"""

    user_group_ids_to_add: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIdsToAdd")
    """The ID of the user group you are associating with the replication group."""

    user_group_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="UserGroupIdsToRemove")
    """The ID of the user group to disassociate from the replication group, meaning the users in the group no longer can
    access the replication group."""

    remove_user_groups: Optional[bool] = Field(default=UNSET, alias="RemoveUserGroups")
    """Removes the user group associated with this replication group."""

    log_delivery_configurations: Optional[list[LogDeliveryConfigurationRequest]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Specifies the destination, format and type of the logs."""

    ip_discovery: Optional[IpDiscoveryVariantWodyikOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type you choose when modifying a cluster, either ipv4 | ipv6. IPv6 is supported for workloads using
    Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 and Memcached engine version 1.6.6 and above on all
    instances built on the Nitro system."""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true. If you are enabling in-transit encryption for an
    existing cluster, you must also set TransitEncryptionMode to preferred."""

    transit_encryption_mode: Optional[TransitEncryptionModeVariantQdyhgkOrStr] = Field(
        default=UNSET, alias="TransitEncryptionMode"
    )
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime. You must set
    TransitEncryptionEnabled to true, for your existing cluster, and set TransitEncryptionMode to preferred in the same
    request to allow both encrypted and unencrypted connections at the same time. Once you migrate all your Valkey or
    Redis OSS clients to use encrypted connections you can set the value to required to allow encrypted connections
    only. Setting TransitEncryptionMode to required is a two-step process that requires you to first set the
    TransitEncryptionMode to preferred, after"""

    cluster_mode: Optional[ClusterModeOrStr] = Field(default=UNSET, alias="ClusterMode")
    """Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to
    Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and
    cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then
    complete cluster mode configuration and set the cluster mode to Enabled."""

    durability: Optional[DurabilityVariantXgnqjmOrStr] = Field(default=UNSET, alias="Durability")
    """Specifies the durability setting for the replication group. Use this parameter to change the durability mode of
    an existing replication group, for example from sync to async or vice versa. For more information, see
    Durability."""


class ActionModifyReplicationGroupRequestDict(TypedDict):
    action: Literal["ModifyReplicationGroup"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    replication_group_description: NotRequired[str]
    primary_cluster_id: NotRequired[str]
    snapshotting_cluster_id: NotRequired[str]
    automatic_failover_enabled: NotRequired[bool]
    multi_az_enabled: NotRequired[bool]
    node_group_id: NotRequired[str]
    cache_security_group_names: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    preferred_maintenance_window: NotRequired[str]
    notification_topic_arn: NotRequired[str]
    cache_parameter_group_name: NotRequired[str]
    notification_topic_status: NotRequired[str]
    apply_immediately: NotRequired[bool]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    snapshot_retention_limit: NotRequired[int]
    snapshot_window: NotRequired[str]
    cache_node_type: NotRequired[str]
    auth_token: NotRequired[str]
    auth_token_update_strategy: NotRequired[AuthTokenUpdateStrategyOrStr]
    user_group_ids_to_add: NotRequired[list[str]]
    user_group_ids_to_remove: NotRequired[list[str]]
    remove_user_groups: NotRequired[bool]
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationRequestDict]]
    ip_discovery: NotRequired[IpDiscoveryVariantWodyikOrStr]
    transit_encryption_enabled: NotRequired[bool]
    transit_encryption_mode: NotRequired[TransitEncryptionModeVariantQdyhgkOrStr]
    cluster_mode: NotRequired[ClusterModeOrStr]
    durability: NotRequired[DurabilityVariantXgnqjmOrStr]
