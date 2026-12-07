from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateSnapshotRequest(SdkBaseModel):
    action: Literal["CreateSnapshot"] = Field(default="CreateSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    replication_group_id: Optional[str] = Field(default=UNSET, alias="ReplicationGroupId")
    """The identifier of an existing replication group. The snapshot is created from this replication group."""

    cache_cluster_id: Optional[str] = Field(default=UNSET, alias="CacheClusterId")
    """The identifier of an existing cluster. The snapshot is created from this cluster."""

    snapshot_name: str = Field(alias="SnapshotName")
    """A name for the snapshot being created. This value is stored as a lowercase string."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the snapshot."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionCreateSnapshotRequestDict(TypedDict):
    action: Literal["CreateSnapshot"]
    version: Literal["2015-02-02"]
    replication_group_id: NotRequired[str]
    cache_cluster_id: NotRequired[str]
    snapshot_name: str
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
