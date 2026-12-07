from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serverless_cache_snapshot import ServerlessCacheSnapshot, ServerlessCacheSnapshotDict


class DeleteServerlessCacheSnapshotResponse(SdkBaseModel):
    serverless_cache_snapshot: Optional[ServerlessCacheSnapshot] = Field(default=UNSET, alias="ServerlessCacheSnapshot")


class DeleteServerlessCacheSnapshotResponseDict(TypedDict):
    serverless_cache_snapshot: NotRequired[ServerlessCacheSnapshotDict]
