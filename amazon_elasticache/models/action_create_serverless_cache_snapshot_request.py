from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateServerlessCacheSnapshotRequest(SdkBaseModel):
    action: Literal["CreateServerlessCacheSnapshot"] = Field(default="CreateServerlessCacheSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_snapshot_name: str = Field(alias="ServerlessCacheSnapshotName")
    """The name for the snapshot being created. Must be unique for the customer account. Available for Valkey, Redis OSS
    and Serverless Memcached only. Must be between 1 and 255 characters. This value is stored as a lowercase string."""

    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The name of an existing serverless cache. The snapshot is created from this cache. Available for Valkey, Redis
    OSS and Serverless Memcached only."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the snapshot. Available for Valkey, Redis OSS and Serverless Memcached
    only. Default: NULL"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to the snapshot resource. A tag is a key-value pair. Available for Valkey, Redis OSS
    and Serverless Memcached only."""


class ActionCreateServerlessCacheSnapshotRequestDict(TypedDict):
    action: Literal["CreateServerlessCacheSnapshot"]
    version: Literal["2015-02-02"]
    serverless_cache_snapshot_name: str
    serverless_cache_name: str
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
