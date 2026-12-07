from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSnapshotMessage(SdkBaseModel):
    snapshot_name: str = Field(alias="SnapshotName")
    """The name of the snapshot to be deleted."""


class DeleteSnapshotMessageDict(TypedDict):
    snapshot_name: str
