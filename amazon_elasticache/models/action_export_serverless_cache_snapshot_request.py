from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionExportServerlessCacheSnapshotRequest(SdkBaseModel):
    action: Literal["ExportServerlessCacheSnapshot"] = Field(default="ExportServerlessCacheSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_snapshot_name: str = Field(alias="ServerlessCacheSnapshotName")
    """The identifier of the serverless cache snapshot to be exported to S3. Available for Valkey and Redis OSS only."""

    s3_bucket_name: str = Field(alias="S3BucketName")
    """Name of the Amazon S3 bucket to export the snapshot to. The Amazon S3 bucket must also be in same region as the
    snapshot. Available for Valkey and Redis OSS only."""


class ActionExportServerlessCacheSnapshotRequestDict(TypedDict):
    action: Literal["ExportServerlessCacheSnapshot"]
    version: Literal["2015-02-02"]
    serverless_cache_snapshot_name: str
    s3_bucket_name: str
