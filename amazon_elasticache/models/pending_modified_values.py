from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_token_status import AuthTokenStatusOrStr
from .enums.transit_encryption_mode import TransitEncryptionModeOrStr
from .pending_log_delivery_configuration import PendingLogDeliveryConfiguration, PendingLogDeliveryConfigurationDict
from .scale_config import ScaleConfig, ScaleConfigDict


class PendingModifiedValues(SdkBaseModel):
    num_cache_nodes: Optional[int] = Field(default=UNSET, alias="NumCacheNodes")
    """The new number of cache nodes for the cluster. For clusters running Valkey or Redis OSS, this value must be 1.
    For clusters running Memcached, this value must be between 1 and 40."""

    cache_node_ids_to_remove: Optional[list[str]] = Field(default=UNSET, alias="CacheNodeIdsToRemove")
    """A list of cache node IDs that are being removed (or will be removed) from the cluster. A node ID is a 4-digit
    numeric identifier (0001, 0002, etc.)."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The new cache engine version that the cluster runs."""

    cache_node_type: Optional[str] = Field(default=UNSET, alias="CacheNodeType")
    """The cache node type that this cluster or replication group is scaled to."""

    auth_token_status: Optional[AuthTokenStatusOrStr] = Field(default=UNSET, alias="AuthTokenStatus")
    """The auth token status"""

    log_delivery_configurations: Optional[list[PendingLogDeliveryConfiguration]] = Field(
        default=UNSET, alias="LogDeliveryConfigurations"
    )
    """The log delivery configurations being modified"""

    transit_encryption_enabled: Optional[bool] = Field(default=UNSET, alias="TransitEncryptionEnabled")
    """A flag that enables in-transit encryption when set to true."""

    transit_encryption_mode: Optional[TransitEncryptionModeOrStr] = Field(default=UNSET, alias="TransitEncryptionMode")
    """A setting that allows you to migrate your clients to use in-transit encryption, with no downtime."""

    scale_config: Optional[ScaleConfig] = Field(default=UNSET, alias="ScaleConfig")


class PendingModifiedValuesDict(TypedDict):
    num_cache_nodes: NotRequired[int]
    cache_node_ids_to_remove: NotRequired[list[str]]
    engine_version: NotRequired[str]
    cache_node_type: NotRequired[str]
    auth_token_status: NotRequired[AuthTokenStatusOrStr]
    log_delivery_configurations: NotRequired[list[PendingLogDeliveryConfigurationDict]]
    transit_encryption_enabled: NotRequired[bool]
    transit_encryption_mode: NotRequired[TransitEncryptionModeOrStr]
    scale_config: NotRequired[ScaleConfigDict]
