from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteServerlessCacheSnapshotRequest(SdkBaseModel):
    serverless_cache_snapshot_name: str = Field(alias="ServerlessCacheSnapshotName")
    """Idenfitier of the snapshot to be deleted. Available for Valkey, Redis OSS and Serverless Memcached only."""


class DeleteServerlessCacheSnapshotRequestDict(TypedDict):
    serverless_cache_snapshot_name: str
