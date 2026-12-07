from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessCacheSnapshotNotFoundFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ServerlessCacheSnapshotNotFoundFaultErrorDict(TypedDict):
    message: NotRequired[str]
