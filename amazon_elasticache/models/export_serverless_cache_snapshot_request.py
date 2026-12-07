from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportServerlessCacheSnapshotRequest(SdkBaseModel):
    serverless_cache_snapshot_name: str = Field(alias="ServerlessCacheSnapshotName")
    """The identifier of the serverless cache snapshot to be exported to S3. Available for Valkey and Redis OSS only."""

    s3_bucket_name: str = Field(alias="S3BucketName")
    """Name of the Amazon S3 bucket to export the snapshot to. The Amazon S3 bucket must also be in same region as the
    snapshot. Available for Valkey and Redis OSS only."""


class ExportServerlessCacheSnapshotRequestDict(TypedDict):
    serverless_cache_snapshot_name: str
    s3_bucket_name: str
