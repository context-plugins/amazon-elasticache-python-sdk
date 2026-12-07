from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnapshotNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class SnapshotNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
