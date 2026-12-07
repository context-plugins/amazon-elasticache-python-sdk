from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopyServerlessCacheSnapshotRequest(SdkBaseModel):
    action: Literal["CopyServerlessCacheSnapshot"] = Field(default="CopyServerlessCacheSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    source_serverless_cache_snapshot_name: str = Field(alias="SourceServerlessCacheSnapshotName")
    """The identifier of the existing serverless cache’s snapshot to be copied. Available for Valkey, Redis OSS and
    Serverless Memcached only."""

    target_serverless_cache_snapshot_name: str = Field(alias="TargetServerlessCacheSnapshotName")
    """The identifier for the snapshot to be created. Available for Valkey, Redis OSS and Serverless Memcached only.
    This value is stored as a lowercase string."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier of the KMS key used to encrypt the target snapshot. Available for Valkey, Redis OSS and Serverless
    Memcached only."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to the target snapshot resource. A tag is a key-value pair. Available for Valkey,
    Redis OSS and Serverless Memcached only. Default: NULL"""


class ActionCopyServerlessCacheSnapshotRequestDict(TypedDict):
    action: Literal["CopyServerlessCacheSnapshot"]
    version: Literal["2015-02-02"]
    source_serverless_cache_snapshot_name: str
    target_serverless_cache_snapshot_name: str
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
