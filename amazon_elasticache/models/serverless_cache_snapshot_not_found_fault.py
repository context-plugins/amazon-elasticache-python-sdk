from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessCacheSnapshotNotFoundFault(SdkBaseModel):
    message: Optional[str] = UNSET


class ServerlessCacheSnapshotNotFoundFaultDict(TypedDict):
    message: NotRequired[str]
