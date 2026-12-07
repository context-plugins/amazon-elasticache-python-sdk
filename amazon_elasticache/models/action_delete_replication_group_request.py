from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteReplicationGroupRequest(SdkBaseModel):
    action: Literal["DeleteReplicationGroup"] = Field(default="DeleteReplicationGroup", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: str = Field(alias="ReplicationGroupId")
    """The identifier for the cluster to be deleted. This parameter is not case sensitive."""

    retain_primary_cluster: Optional[bool] = Field(default=UNSET, alias="RetainPrimaryCluster")
    """If set to true, all of the read replicas are deleted, but the primary node is retained."""

    final_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="FinalSnapshotIdentifier")
    """The name of a final node group (shard) snapshot. ElastiCache creates the snapshot from the primary node in the
    cluster, rather than one of the replicas; this is to ensure that it captures the freshest data. After the final
    snapshot is taken, the replication group is immediately deleted."""


class ActionDeleteReplicationGroupRequestDict(TypedDict):
    action: Literal["DeleteReplicationGroup"]
    version: Literal["2015-02-02"]
    replication_group_id: str
    retain_primary_cluster: NotRequired[bool]
    final_snapshot_identifier: NotRequired[str]
