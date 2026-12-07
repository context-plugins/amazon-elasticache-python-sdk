from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_token_status import AuthTokenStatusOrStr
from .enums.automatic_failover_status import AutomaticFailoverStatusOrStr
from .enums.cluster_mode import ClusterModeOrStr
from .enums.transit_encryption_mode import TransitEncryptionModeOrStr
from .pending_log_delivery_configuration import PendingLogDeliveryConfiguration, PendingLogDeliveryConfigurationDict
from .resharding_status import ReshardingStatus, ReshardingStatusDict
from .user_groups_update_status import UserGroupsUpdateStatus, UserGroupsUpdateStatusDict


class ReplicationGroupPendingModifiedValues(SdkBaseModel):
    primary_cluster_id: Optional[str] = Field(default=UNSET, alias="PrimaryClusterId")
    """The primary cluster ID that is applied immediately (if --apply-immediately was specified), or during the next
    maintenance window."""

    automatic_failover_status: Optional[AutomaticFailoverStatusOrStr] = Field(
        default=UNSET, alias="AutomaticFailoverStatus"
    )
    """Indicates the status of automatic failover for this Valkey or Redis OSS replication group."""

    resharding: Optional[ReshardingStatus] = Field(default=UNSET, alias="Resharding")
    auth_token_status: Optional[AuthTokenStatusOrStr] = Field(default=UNSET, alias="AuthTokenStatus")
    """The auth token status"""

    user_groups: Optional[UserGroupsUpdateStatus] = Field(default=UNSET, alias="UserGroups")
    log_delivery_configurations: Optional[list[PendingLogDeliveryConfiguration]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """The log delivery configurations being modified"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true."""

    transit_encryption_mode: Optional[TransitEncryptionModeOrStr] = Field(default=UNSET, alias="TransitEncryptionMode")
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime."""

    cluster_mode: Optional[ClusterModeOrStr] = Field(default=UNSET, alias="ClusterMode")
    """Enabled or Disabled. To modify cluster mode from Disabled to Enabled, you must first set the cluster mode to
    Compatible. Compatible mode allows your Valkey or Redis OSS clients to connect using both cluster mode enabled and
    cluster mode disabled. After you migrate all Valkey or Redis OSS clients to use cluster mode enabled, you can then
    complete cluster mode configuration and set the cluster mode to Enabled."""


class ReplicationGroupPendingModifiedValuesDict(TypedDict):
    primary_cluster_id: NotRequired[str]
    automatic_failover_status: NotRequired[AutomaticFailoverStatusOrStr]
    resharding: NotRequired[ReshardingStatusDict]
    auth_token_status: NotRequired[AuthTokenStatusOrStr]
    user_groups: NotRequired[UserGroupsUpdateStatusDict]
    log_delivery_configurations: NotRequired[list[PendingLogDeliveryConfigurationDict]]
    transit_encryption_enabled: NotRequired[bool]
    transit_encryption_mode: NotRequired[TransitEncryptionModeOrStr]
    cluster_mode: NotRequired[ClusterModeOrStr]
