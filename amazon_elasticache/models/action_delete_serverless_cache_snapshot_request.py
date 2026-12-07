from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteServerlessCacheSnapshotRequest(SdkBaseModel):
    action: Literal["DeleteServerlessCacheSnapshot"] = Field(default="DeleteServerlessCacheSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    serverless_cache_snapshot_name: str = Field(alias="ServerlessCacheSnapshotName")
    """Idenfitier of the snapshot to be deleted. Available for Valkey, Redis OSS and Serverless Memcached only."""


class ActionDeleteServerlessCacheSnapshotRequestDict(TypedDict):
    action: Literal["DeleteServerlessCacheSnapshot"]
    version: Literal["2015-02-02"]
    serverless_cache_snapshot_name: str
