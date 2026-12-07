from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteServerlessCacheRequest(SdkBaseModel):
    action: Literal["DeleteServerlessCache"] = Field(default="DeleteServerlessCache", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_name: str = Field(alias="ServerlessCacheName")
    """The identifier of the serverless cache to be deleted."""

    final_snapshot_name: Optional[str] = Field(default=UNSET, alias="FinalSnapshotName")
    """Name of the final snapshot to be taken before the serverless cache is deleted. Available for Valkey, Redis OSS
    and Serverless Memcached only. Default: NULL, i.e. a final snapshot is not taken."""


class ActionDeleteServerlessCacheRequestDict(TypedDict):
    action: Literal["DeleteServerlessCache"]
    version: Literal["2015-02-02"]
    serverless_cache_name: str
    final_snapshot_name: NotRequired[str]
