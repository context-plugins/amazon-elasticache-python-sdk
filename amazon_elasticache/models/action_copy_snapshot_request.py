from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopySnapshotRequest(SdkBaseModel):
    action: Literal["CopySnapshot"] = Field(default="CopySnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    source_snapshot_name: str = Field(alias="SourceSnapshotName")
    """The name of an existing snapshot from which to make a copy."""

    target_snapshot_name: str = Field(alias="TargetSnapshotName")
    """A name for the snapshot copy. ElastiCache does not permit overwriting a snapshot, therefore this name must be
    unique within its context - ElastiCache or an Amazon S3 bucket if exporting. This value is stored as a lowercase
    string."""

    target_bucket: Optional[str] = Field(default=UNSET, alias="TargetBucket")
    """The Amazon S3 bucket to which the snapshot is exported. This parameter is used only when exporting a snapshot for
    external access. When using this parameter to export a snapshot, be sure Amazon ElastiCache has the needed
    permissions to this S3 bucket. For more information, see Step 2: Grant ElastiCache Access to Your Amazon S3 Bucket
    in the Amazon ElastiCache User Guide. For more information, see Exporting a Snapshot in the Amazon ElastiCache User
    Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key used to encrypt the target snapshot."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag
    value, although null is accepted."""


class ActionCopySnapshotRequestDict(TypedDict):
    action: Literal["CopySnapshot"]
    version: Literal["2015-02-02"]
    source_snapshot_name: str
    target_snapshot_name: str
    target_bucket: NotRequired[str]
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
