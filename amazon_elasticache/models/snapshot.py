from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.automatic_failover_snapshot import AutomaticFailoverSnapshotOrStr
from .enums.data_tiering import DataTieringOrStr
from .enums.durability_snapshot import DurabilitySnapshotOrStr
from .node_snapshot import NodeSnapshot, NodeSnapshotDict


class Snapshot(SdkBaseModel):
    snapshot_name: Optional[str] = Field(default=UNSET, alias="SnapshotName")
    """The name of a snapshot. For an automatic snapshot, the name is system-generated. For a manual snapshot, this is
    the user-provided name."""

    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The unique identifier of the source replication group."""

    replication_group_description: Optional[str] = Field(default=UNSET, alias="ReplicationGroupDescription")
    """A description of the source replication group."""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The user-supplied identifier of the source cluster."""

    snapshot_status: Optional[str] = Field(default=UNSET, alias="SnapshotStatus")
    """The status of the snapshot. Valid values: creating | available | restoring | copying | deleting."""

    snapshot_source: Optional[str] = Field(default=UNSET, alias="SnapshotSource")
    """Indicates whether the snapshot is from an automatic backup (automated) or was created manually (manual)."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The name of the compute and memory capacity node type for the source cluster. The following node types are
    supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational
    power at lower cost when compared to their equivalent previous generation counterparts. General purpose: Current
    generation: M7g node types: cache.m7g.large, cache.m7g.xlarge, cache.m7g.2xlarge, cache.m7g.4xlarge,
    cache.m7g.8xlarge, cache.m7g.12xlarge, cache.m7g.16xlarge For region availability, see Supported Node Types M6g node
    types (available only for Redis OSS engine versio"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The name of the cache engine (memcached or redis) used by the source cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The version of the cache engine version that is used by the source cluster."""

    num_cache_nodes: Optional[int] = Field(default=UNSET, alias="NumCacheNodes")
    """The number of cache nodes in the source cluster. For clusters running Valkey or Redis OSS, this value must be 1.
    For clusters running Memcached, this value must be between 1 and 40."""

    preferred_availability_zone: Optional[str] = Field(default=UNSET, alias="PreferredAvailabilityZone")
    """The name of the Availability Zone in which the source cluster is located."""

    preferred_outpost_arn: Optional[str] = Field(default=UNSET, alias="PreferredOutpostArn")
    """The ARN (Amazon Resource Name) of the preferred outpost."""

    cache_cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CacheClusterCreateTime")
    """The date and time when the source cluster was created."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range
    in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid
    values for ddd are: sun mon tue wed thu fri sat Example: sun:23:00-mon:01:30"""

    topic_arn: Optional[str] = Field(default=UNSET, alias="TopicArn")
    """The Amazon Resource Name (ARN) for the topic used by the source cluster for publishing notifications."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port number used by each cache nodes in the source cluster."""

    cache_parameter_group_name: Optional[str] = Field(default=UNSET, alias="CacheParameterGroupName")
    """The cache parameter group that is associated with the source cluster."""

    cache_subnet_group_name: Optional[str] = Field(default=UNSET, alias="CacheSubnetGroupName")
    """The name of the cache subnet group associated with the source cluster."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The Amazon Virtual Private Cloud identifier (VPC ID) of the cache subnet group for the source cluster."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """If you are running Valkey 7.2 and above or Redis OSS engine version 6.0 and above, set this parameter to yes if
    you want to opt-in to the next auto minor version upgrade campaign. This parameter is disabled for previous
    versions."""

    snapshot_retention_limit: Optional[int] = Field(default=UNSET, alias="SnapshotRetentionLimit")
    """For an automatic snapshot, the number of days for which ElastiCache retains the snapshot before deleting it. For
    manual snapshots, this field reflects the SnapshotRetentionLimit for the source cluster when the snapshot was
    created. This field is otherwise ignored: Manual snapshots do not expire, and can only be deleted using the
    DeleteSnapshot operation. Important If the value of SnapshotRetentionLimit is set to zero (0), backups are turned
    off."""

    snapshot_window: Optional[str] = Field(default=UNSET, alias="SnapshotWindow")
    """The daily time range during which ElastiCache takes daily snapshots of the source cluster."""

    num_node_groups: Optional[int] = Field(default=UNSET, alias="NumNodeGroups")
    """The number of node groups (shards) in this snapshot. When restoring from a snapshot, the number of node groups
    (shards) in the snapshot and in the restored replication group must be the same."""

    automatic_failover: Optional[AutomaticFailoverSnapshotOrStr] = Field(default=UNSET, alias="AutomaticFailover")
    """Indicates the status of automatic failover for the source Valkey or Redis OSS replication group."""

    node_snapshots: Optional[list[NodeSnapshot]] = Field(default=UNSET, alias="NodeSnapshots")
    """A list of the cache nodes in the source cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the snapshot."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN (Amazon Resource Name) of the snapshot."""

    data_tiering: Optional[DataTieringOrStr] = Field(default=UNSET, alias="DataTiering")
    """Enables data tiering. Data tiering is only supported for replication groups using the r6gd node type. This
    parameter must be set to true when using r6gd nodes. For more information, see Data tiering."""

    durability: Optional[DurabilitySnapshotOrStr] = Field(default=UNSET, alias="Durability")
    """The durability setting of the cluster when the snapshot was taken. When restoring from this snapshot, the cluster
    uses this durability setting unless overridden in the restore request. For more information, see Durability."""


class SnapshotDict(TypedDict):
    snapshot_name: NotRequired[str]
    replication_group_id: NotRequired[str]
    replication_group_description: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    snapshot_status: NotRequired[str]
    snapshot_source: NotRequired[str]
    cache_node_type: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    num_cache_nodes: NotRequired[int]
    preferred_availability_zone: NotRequired[str]
    preferred_outpost_arn: NotRequired[str]
    cache_cluster_create_time: NotRequired[RFC3339DateTime]
    preferred_maintenance_window: NotRequired[str]
    topic_arn: NotRequired[str]
    port: NotRequired[int]
    cache_parameter_group_name: NotRequired[str]
    cache_subnet_group_name: NotRequired[str]
    vpc_id: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    snapshot_retention_limit: NotRequired[int]
    snapshot_window: NotRequired[str]
    num_node_groups: NotRequired[int]
    automatic_failover: NotRequired[AutomaticFailoverSnapshotOrStr]
    node_snapshots: NotRequired[list[NodeSnapshotDict]]
    kms_key_id: NotRequired[str]
    arn: NotRequired[str]
    data_tiering: NotRequired[DataTieringOrStr]
    durability: NotRequired[DurabilitySnapshotOrStr]
