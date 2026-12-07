from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteSnapshotRequest(SdkBaseModel):
    action: Literal["DeleteSnapshot"] = Field(default="DeleteSnapshot", alias="Action")
    version: Literal["2015-02-02"] = Field(default="2015-02-02", alias="Version")
    snapshot_name: str = Field(alias="SnapshotName")
    """The name of the snapshot to be deleted."""


class ActionDeleteSnapshotRequestDict(TypedDict):
    action: Literal["DeleteSnapshot"]
    version: Literal["2015-02-02"]
    snapshot_name: str
