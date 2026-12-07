from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_token_update_strategy import AuthTokenUpdateStrategyOrStr
from .enums.az_mode_amazon_elasti_cache_operations_api import AzModeAmazonElastiCacheOperationsApiOrStr
from .enums.ip_discovery_variant_ttumqa import IpDiscoveryVariantTtumqaOrStr
from .log_delivery_configuration_request import LogDeliveryConfigurationRequest, LogDeliveryConfigurationRequestDict
from .scale_config import ScaleConfig, ScaleConfigDict


class ActionModifyCacheClusterRequest(SdkBaseModel):
    action: Literal["ModifyCacheCluster"] = Field(default="ModifyCacheCluster", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    cache_cluster_id: str = Field(alias="CacheClusterId")
    """The cluster identifier. This value is stored as a lowercase string."""

    num_cache_nodes: Optional[int] = Field(default=UNSET, alias="NumCacheNodes")
    """The number of cache nodes that the cluster should have. If the value for NumCacheNodes is greater than the sum of
    the number of current cache nodes and the number of cache nodes pending creation (which may be zero), more nodes are
    added. If the value is less than the number of existing cache nodes, nodes are removed. If the value is equal to the
    number of current cache nodes, any pending add or remove requests are canceled. If you are removing cache nodes, you
    must use the CacheNodeIdsToRemove parameter to provide the IDs of the specific cache nodes to remove. For clusters
    running Valkey or Re"""

    cache_node_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="CacheNodeIdsToRemove")
    """A list of cache node IDs to be removed. A node ID is a numeric identifier (0001, 0002, etc.). This parameter is
    only valid when NumCacheNodes is less than the existing number of cache nodes. The number of cache node IDs supplied
    in this parameter must match the difference between the existing number of cache nodes in the cluster or pending
    cache nodes, whichever is greater, and the value of NumCacheNodes in the request. For example: If you have 3 active
    cache nodes, 7 pending cache nodes, and the number of cache nodes in this ModifyCacheCluster call is 5, you must
    list 2 (7 - 5) cache node IDs"""

    az_mode: Optional[AzModeAmazonElastiCacheOperationsApiOrStr] = Field(default=UNSET, alias="AZMode")
    """Specifies whether the new nodes in this Memcached cluster are all created in a single Availability Zone or
    created across multiple Availability Zones. Valid values: single-az | cross-az. This option is only supported for
    Memcached clusters. You cannot specify single-az if the Memcached cluster already has cache nodes in different
    Availability Zones. If cross-az is specified, existing Memcached nodes remain in their current Availability Zone.
    Only newly created nodes are located in different Availability Zones."""

    new_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="NewAvailabilityZones")
    """This option is only supported on Memcached clusters. The list of Availability Zones where the new Memcached cache
    nodes are created. This parameter is only valid when NumCacheNodes in the request is greater than the sum of the
    number of active cache nodes and the number of cache nodes pending creation (which may be zero). The number of
    Availability Zones supplied in this list must match the cache nodes being added in this request. Scenarios: Scenario
    1: You have 3 active nodes and wish to add 2 nodes. Specify NumCacheNodes=5 (3 + 2) and optionally specify two
    Availability Zones for the two new"""

    cache_security_group_names: Optional[list[str]] = Field(default=UNSET, alias="CacheSecurityGroupNames")
    """A list of cache security group names to authorize on this cluster. This change is asynchronously applied as soon
    as possible. You can use this parameter only with clusters that are created outside of an Amazon Virtual Private
    Cloud (Amazon VPC). Constraints: Must contain no more than 255 alphanumeric characters. Must not be "Default"."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """Specifies the VPC Security Groups associated with the cluster. This parameter can be used only with clusters that
    are created in an Amazon Virtual Private Cloud (Amazon VPC)."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid
    values for ddd are: sun mon tue wed thu fri sat Example: sun:23:00-mon:01:30"""

    notification_topic_arn: Optional[str] = Field(default=UNSET, alias="NotificationTopicArn")
    """The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications are sent. The Amazon SNS topic
    owner must be same as the cluster owner."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The name of the cache parameter group to apply to this cluster. This change is asynchronously applied as soon as
    possible for parameters when the ApplyImmediately parameter is specified as true for this request."""

    notification_topic_status: Optional[str] = Field(default=UNSET, alias="NotificationTopicStatus")
    """The status of the Amazon SNS notification topic. Notifications are sent only if the status is active. Valid
    values: active | inactive"""

    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    """If true, this parameter causes the modifications in this request and any pending modifications to be applied,
    asynchronously and as soon as possible, regardless of the PreferredMaintenanceWindow setting for the cluster. If
    false, changes to the cluster are applied on the next maintenance reboot, or the next failure reboot, whichever
    occurs first. If you perform a ModifyCacheCluster before a pending modification is applied, the pending modification
    is replaced by the newer modification. However, a pending node-count increase on Memcached clusters cannot be
    superseded by a request to add fewer n"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine type used by the cache cluster. The options are valkey, memcached or redis."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The upgraded version of the cache engine to be run on the cache nodes. Important: You can upgrade to a newer
    engine version (see Selecting a Cache Engine and Version), but you cannot downgrade to an earlier engine version. If
    you want to use an earlier engine version, you must delete the existing cluster and create it anew with the earlier
    engine version."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey 7.2 or Redis OSS engine version 6.0 or later, set this parameter to yes to opt-in to
    the next auto minor version upgrade campaign. This parameter is disabled for previous versions."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """The number of days for which ElastiCache retains automatic cluster snapshots before deleting them. For example,
    if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted.
    If the value of SnapshotRetentionLimit is set to zero (0), backups are turned off."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range (in UTC) during which ElastiCache begins taking a daily snapshot of your cluster."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """A valid cache node type that you want to scale this cluster up to."""

    auth_token: Optional[str] = Field(default=UNSET, alias="AuthToken")
    """Reserved parameter. The password used to access a password protected server. This parameter must be specified
    with the auth-token-update parameter. Password constraints: Must be only printable ASCII characters Must be at least
    16 characters and no more than 128 characters in length Cannot contain any of the following characters: '/', '"', or
    '@', '%' For more information, see AUTH password at AUTH."""

    auth_token_update_strategy: Optional[AuthTokenUpdateStrategyOrStr] = Field(
        default=UNSET, alias="AuthTokenUpdateStrategy"
    )
    """Specifies the strategy to use to update the AUTH token. This parameter must be specified with the auth-token
    parameter. Possible values: ROTATE - default, if no update strategy is provided SET - allowed only after ROTATE
    DELETE - allowed only when transitioning to RBAC For more information, see Authenticating Users with AUTH"""

    log_delivery_configurations: Optional[list[LogDeliveryConfigurationRequest]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """Specifies the destination, format and type of the logs."""

    ip_discovery: Optional[IpDiscoveryVariantTtumqaOrStr] = Field(default=UNSET, alias="IpDiscovery")
    """The network type you choose when modifying a cluster, either ipv4 | ipv6. IPv6 is supported for workloads using
    Valkey 7.2 and above, Redis OSS engine version 6.2 to 7.1 or Memcached engine version 1.6.6 and above on all
    instances built on the Nitro system."""

    scale_config: Optional[ScaleConfig] = Field(default=UNSET, alias="ScaleConfig")


class ActionModifyCacheClusterRequestDict(TypedDict):
    action: Literal["ModifyCacheCluster"]
    version: Literal["2015-02-02"]
    cache_cluster_id: str
    num_cache_nodes: NotRequired[int]
    cache_node_ids_to_remove: NotRequired[list[str]]
    az_mode: NotRequired[AzModeAmazonElastiCacheOperationsApiOrStr]
    new_availability_zones: NotRequired[list[str]]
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
    log_delivery_configurations: NotRequired[list[LogDeliveryConfigurationRequestDict]]
    ip_discovery: NotRequired[IpDiscoveryVariantTtumqaOrStr]
    scale_config: NotRequired[ScaleConfigDict]
