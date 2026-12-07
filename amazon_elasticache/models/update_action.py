from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cache_node_update_status import CacheNodeUpdateStatus, CacheNodeUpdateStatusDict
from .enums.service_update_severity import ServiceUpdateSeverityOrStr
from .enums.service_update_status_update_action import ServiceUpdateStatusUpdateActionOrStr
from .enums.service_update_type import ServiceUpdateTypeOrStr
from .enums.sla_met import SlaMetOrStr
from .enums.update_action_status_update_action import UpdateActionStatusUpdateActionOrStr
from .node_group_update_status import NodeGroupUpdateStatus, NodeGroupUpdateStatusDict


class UpdateAction(SdkBaseModel):
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The ID of the replication group"""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The ID of the cache cluster"""

    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    service_update_release_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ServiceUpdateReleaseDate")
    """The date the update is first available"""

    service_update_severity: Optional[ServiceUpdateSeverityOrStr] = Field(default=UNSET, alias="ServiceUpdateSeverity")
    """The severity of the service update"""

    service_update_status: Optional[ServiceUpdateStatusUpdateActionOrStr] = Field(
        default=UNSET, alias="ServiceUpdateStatus"
    )
    """The status of the service update"""

    service_update_recommended_apply_by_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ServiceUpdateRecommendedApplyByDate"
    )
    """The recommended date to apply the service update to ensure compliance. For information on compliance, see
    Self-Service Security Updates for Compliance."""

    service_update_type: Optional[ServiceUpdateTypeOrStr] = Field(default=UNSET, alias="ServiceUpdateType")
    """Reflects the nature of the service update"""

    update_action_available_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateActionAvailableDate")
    """The date that the service update is available to a replication group"""

    update_action_status: Optional[UpdateActionStatusUpdateActionOrStr] = Field(
        default=UNSET, alias="UpdateActionStatus"
    )
    """The status of the update action"""

    nodes_updated: Optional[str] = Field(default=UNSET, alias="NodesUpdated")
    """The progress of the service update on the replication group"""

    update_action_status_modified_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="UpdateActionStatusModifiedDate"
    )
    """The date when the UpdateActionStatus was last modified"""

    sla_met: Optional[SlaMetOrStr] = Field(default=UNSET, alias="SlaMet")
    """If yes, all nodes in the replication group have been updated by the recommended apply-by date. If no, at least
    one node in the replication group have not been updated by the recommended apply-by date. If N/A, the replication
    group was created after the recommended apply-by date."""

    node_group_update_status: Optional[list[NodeGroupUpdateStatus]] = Field(
        default=UNSET, alias="NodeGroupUpdateStatus"
    )
    """The status of the service update on the node group"""

    cache_node_update_status: Optional[list[CacheNodeUpdateStatus]] = Field(
        default=UNSET, alias="CacheNodeUpdateStatus"
    )
    """The status of the service update on the cache node"""

    estimated_update_time: Optional[str] = Field(default=UNSET, alias="EstimatedUpdateTime")
    """The estimated length of time for the update to complete"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached."""


class UpdateActionDict(TypedDict):
    replication_group_id: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    service_update_name: NotRequired[str]
    service_update_release_date: NotRequired[RFC3339DateTime]
    service_update_severity: NotRequired[ServiceUpdateSeverityOrStr]
    service_update_status: NotRequired[ServiceUpdateStatusUpdateActionOrStr]
    service_update_recommended_apply_by_date: NotRequired[RFC3339DateTime]
    service_update_type: NotRequired[ServiceUpdateTypeOrStr]
    update_action_available_date: NotRequired[RFC3339DateTime]
    update_action_status: NotRequired[UpdateActionStatusUpdateActionOrStr]
    nodes_updated: NotRequired[str]
    update_action_status_modified_date: NotRequired[RFC3339DateTime]
    sla_met: NotRequired[SlaMetOrStr]
    node_group_update_status: NotRequired[list[NodeGroupUpdateStatusDict]]
    cache_node_update_status: NotRequired[list[CacheNodeUpdateStatusDict]]
    estimated_update_time: NotRequired[str]
    engine: NotRequired[str]
