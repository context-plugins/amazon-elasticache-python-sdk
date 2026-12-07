from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteServerlessCacheRequest(SdkBaseModel):
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The identifier of the serverless cache to be deleted."""

    final_snapshot_name: Optional[str] = Field(default=UNSET, alias="FinalSnapshotName")
    """Name of the final snapshot to be taken before the serverless cache is deleted. Available for Valkey, Redis OSS
    and Serverless Memcached only. Default: NULL, i.e. a final snapshot is not taken."""


class DeleteServerlessCacheRequestDict(TypedDict):
    serverless_cache_name: str
    final_snapshot_name: NotRequired[str]
