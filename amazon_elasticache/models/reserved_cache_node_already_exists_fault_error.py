from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservedCacheNodeAlreadyExistsFaultError(SdkBaseModel):
    message: Optional[str] = UNSET


class ReservedCacheNodeAlreadyExistsFaultErrorDict(TypedDict):
    message: NotRequired[str]
