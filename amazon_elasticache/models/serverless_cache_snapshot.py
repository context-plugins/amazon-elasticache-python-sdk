from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .serverless_cache_configuration import ServerlessCacheConfiguration, ServerlessCacheConfigurationDict


class ServerlessCacheSnapshot(SdkBaseModel):
    serverless_cache_snapshot_name: Optional[str] = Field(default=UNSET, alias="ServerlessCacheSnapshotName")
    """The identifier of a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless Memcached only."""

    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The Amazon Resource Name (ARN) of a serverless cache snapshot. Available for Valkey, Redis OSS and Serverless
    Memcached only."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the Amazon Web Services Key Management Service (KMS) key of a serverless cache snapshot. Available for
    Valkey, Redis OSS and Serverless Memcached only."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    """The type of snapshot of serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time that the source serverless cache's metadata and cache data set was obtained for the snapshot.
    Available for Valkey, Redis OSS and Serverless Memcached only."""

    expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiryTime")
    """The time that the serverless cache snapshot will expire. Available for Valkey, Redis OSS and Serverless Memcached
    only."""

    bytes_used_for_cache: Optional[str] = Field(default=UNSET, alias="BytesUsedForCache")
    """The total size of a serverless cache snapshot, in bytes. Available for Valkey, Redis OSS and Serverless Memcached
    only."""

    serverless_cache_configuration: Optional[ServerlessCacheConfiguration] = Field(
        default=UNSET, alias="ServerlessCacheConfiguration"
    )


class ServerlessCacheSnapshotDict(TypedDict):
    serverless_cache_snapshot_name: NotRequired[str]
    arn: NotRequired[str]
    kms_key_id: NotRequired[str]
    snapshot_type: NotRequired[str]
    status: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    expiry_time: NotRequired[RFC3339DateTime]
    bytes_used_for_cache: NotRequired[str]
    serverless_cache_configuration: NotRequired[ServerlessCacheConfigurationDict]
