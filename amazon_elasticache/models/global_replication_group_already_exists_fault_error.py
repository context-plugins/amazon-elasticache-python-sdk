from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalReplicationGroupAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalReplicationGroupAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
