from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidGlobalReplicationGroupStateFault(SdkBaseModel):
    message: Optional[str] = UNSET


class InvalidGlobalReplicationGroupStateFaultDict(TypedDict):
    message: NotRequired[str]
