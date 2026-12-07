from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot import Snapshot, SnapshotDict


class CreateSnapshotResult(SdkBaseModel):
    snapshot: Optional[Snapshot] = Field(default=UNSET, alias="Snapshot")


class CreateSnapshotResultDict(TypedDict):
    snapshot: NotRequired[SnapshotDict]
