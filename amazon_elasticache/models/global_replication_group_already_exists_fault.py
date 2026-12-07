from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalReplicationGroupAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET


class GlobalReplicationGroupAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
